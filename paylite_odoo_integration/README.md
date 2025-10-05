# PayLite Odoo Integration

This module integrates Odoo vendor bills with the PayLite payment tracking system.

## Features

- Check payment status from PayLite API directly from vendor bills
- Store PayLite transaction details and status
- Real-time status updates via API
- Secure API key management
- Duplicate transaction prevention
- Comprehensive error handling and logging

## Technical Specifications

- Odoo Version: 18.0
- Dependencies: account
- External API: PayLite REST API
- Authentication: Bearer token

## Installation

1. Copy the module to your Odoo addons directory
2. Update the module list in Odoo
3. Install the module from Apps menu
4. Configure PayLite API key in Settings -> Technical -> System Parameters:
   - Key: `paylite.api_key`
   - Value: Your PayLite API key

## Configuration

1. System Parameters (required):
   - `paylite.api_key`: Your PayLite API authentication key
   - `paylite.api_url`: PayLite API base URL (default: https://api.paylite.com)

## Usage

1. Open a vendor bill
2. Click "Check Payment Status" button
3. System will:
   - Connect to PayLite API
   - Fetch latest payment status
   - Update bill with status information
   - Display results in the PayLite Information section

## Security

- API key stored securely in system parameters
- Standard Odoo access rights apply
- SQL constraints prevent duplicate transactions
- Comprehensive error logging

## Fields Added to Vendor Bills

- PayLite Status (paid/failed/processing)
- PayLite Transaction ID
- Paid At timestamp

## Error Handling

- API timeout handling (10-second timeout)
- Network error management
- Duplicate transaction prevention
- User-friendly error messages
- Detailed logging for troubleshooting

## Support

For issues and support:
- Contact your https://nandakishore.odoo.com/
- Email: nandakishoredasm@gmail.com
