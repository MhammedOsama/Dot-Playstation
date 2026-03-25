from odoo import fields, models


class ResConfigSettings(models.TransientModel):
  _inherit = "res.config.settings"
  
  default_session_rounding = fields.Integer(
    string="Default Session Rounding (Minutes)",
    config_parameter = "dot_playstation_base.default_session_rounding",
    default = 30
  )
  allow_session_pause  = fields.Boolean(
    string="Allow Session Pause",
    config_parameter = "dot_playstation_base.allow_session_pause",
    default = True
  )
  default_currency_note  = fields.Char(
    string="Pricing Note",
    config_parameter = "dot_playstation_base.default_currency_note",
    default = "All session prices are managed in local currency."
  )
  