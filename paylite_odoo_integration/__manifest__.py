# -*- coding: utf-8 -*-
#############################################################################
#
#    Author: Nandakishore M(<https://nandakishore.odoo.com/>)
#
#    You can modify it under the terms of the GNU AFFERO
#    GENERAL PUBLIC LICENSE (AGPL v3), Version 3.
#
#    This program is distributed in the hope that it will be useful,
#    but WITHOUT ANY WARRANTY; without even the implied warranty of
#    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#    GNU AFFERO GENERAL PUBLIC LICENSE (AGPL v3) for more details.
#
#    You should have received a copy of the GNU AFFERO GENERAL PUBLIC LICENSE
#    (AGPL v3) along with this program.
#    If not, see <http://www.gnu.org/licenses/>.
#
#############################################################################
{
    'name': 'PayLite Odoo Integration',
    'version': '18.0.1.0.0',
    'category': 'Accounting',
    'summary': 'Integrate PayLite with Odoo for seamless payment processing',
    'description': """This module integrates PayLite with Odoo, enabling 
    seamless payment processing and management.""",
    'maintainer': 'Nandakishore M',
    'company': 'Nandakishore M',
    'website': 'https://nandakishore.odoo.com/',
    'depends': ['account'],
    'data': [
        'data/system_params.xml',
        'views/account_move_views.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
