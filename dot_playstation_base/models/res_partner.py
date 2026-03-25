from odoo import fields, models

class ResPartner(models.Model):
  _inherit = "res.partner"
  
  is_playstation_customer = fields.Boolean(
    string="PlayStation Customer",
    help = "Indicates whether this contact is a PlayStation customer."
  )
  nickname = fields.Char(
    string="Nickname"
  )
  gaming_notes = fields.Text(
    string="Gaming Notes"
  )
  
  