from odoo import models, fields, _
from odoo.exceptions import UserError
import requests
from datetime import datetime
import logging

_logger = logging.getLogger(__name__)


class AccountMove(models.Model):
    """Extend account.move to include PayLite payment status fields and methods."""
    _inherit = 'account.move'

    x_paylite_status = fields.Selection([
        ('paid', 'Paid'),
        ('failed', 'Failed'),
        ('processing', 'Processing')
    ], string='PayLite Status', copy=False, readonly=True,
    help='Status of the payment from PayLite')
    x_paylite_txn = fields.Char('PayLite Transaction ID', copy=False, readonly=True,
                                help='Unique transaction ID from PayLite')
    x_paylite_paid_at = fields.Datetime('Paid At', copy=False, readonly=True,
                                        help='Payment timestamp from PayLite')

    _sql_constraints = [
        ('unique_paylite_txn', 'UNIQUE(x_paylite_txn)',
         'PayLite transaction ID must be unique!')
    ]

    def action_check_paylite_status(self):
        """Check payment status from PayLite API"""
        self.ensure_one()
        if self.move_type != 'in_invoice':
            raise UserError(_('PayLite status check is only available for vendor bills.'))

        # Get API configuration
        api_key = self.env['ir.config_parameter'].sudo().get_param('paylite.api_key')
        if api_key == 'YOUR_API_KEY_HERE' or not api_key:
            raise UserError(_('PayLite API key is not configured.'))

        api_url = self.env['ir.config_parameter'].sudo().get_param(
            'paylite.api_url', 'https://api.paylite.com')

        try:
            response = requests.get(
                f"{api_url}/v1/payments/status",
                params={'invoice_number': self.name},
                headers={'Authorization': f'Bearer {api_key}'},
                timeout=10
            )
            response.raise_for_status()
            data = response.json()

            # Check if transaction ID already exists on another bill
            if data.get('transaction_id'):
                existing_bill = self.search([
                    ('x_paylite_txn', '=', data['transaction_id']),
                    ('id', '!=', self.id)
                ], limit=1)
                if existing_bill:
                    raise UserError(_(
                        'Transaction ID %s already exists on bill %s',
                        data['transaction_id'], existing_bill.name
                    ))

            # Convert ISO string("2025-09-20T14:20:00Z") to Python datetime (UTC)
            iso_value = data.get('paid_at')
            paid_at_dt = datetime.fromisoformat(iso_value.replace("Z", ""))

            # Update bill with PayLite data
            self.write({
                'x_paylite_status': data.get('status'),
                'x_paylite_txn': data.get('transaction_id'),
                'x_paylite_paid_at': paid_at_dt,
            })

            self.message_post(body=_(
                'PayLite status updated to: %s (Transaction: %s)',
                data.get('status'), data.get('transaction_id')
            ))

            return {
                'type': 'ir.actions.client',
                'tag': 'display_notification',
                'params': {
                    'title': _('Success'),
                    'message': _('Payment status updated successfully.'),
                    'type': 'success',
                }
            }

        except requests.exceptions.Timeout:
            _logger.error('PayLite API timeout for invoice %s', self.name)
            raise UserError(_('Connection timeout. Please try again later.'))
        except requests.exceptions.RequestException as e:
            _logger.error('PayLite API error for invoice %s: %s', self.name, str(e))
            raise UserError(_('Failed to connect to PayLite. Please try again later.'))
        except Exception as e:
            _logger.error('Error processing PayLite status for invoice %s: %s', self.name, str(e))
            raise UserError(_('Failed to process payment status.'))
