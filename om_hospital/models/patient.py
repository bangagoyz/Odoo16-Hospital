from odoo import api, fields, models
from odoo.odoo.exceptions import ValidationError


class HospitalPatient(models.Model):
    _name = "hospital.patient"
    _inherit = 'mail.thread'
    _description = "hospital record"

    name = fields.Char(string= 'Name', required =True, tracking= True)
    age = fields.Integer(string= 'Age', tracking= True)
    is_Child = fields.Boolean(string= 'is a Child?', tracking= True)
    notes = fields.Text(string='Notes')
    gender = fields.Selection([('male', 'Male'), ('female', 'Female')], string='Gender', tracking= True)
    capitalized_name = fields.Char(string='Capitalized Name', compute='_compute_capitalized_name', store=True)

    @api.constrains('is_Child', age)
    def _check_child_age(self):
        for rec in self:
            if rec.is_Child and rec.age == 0:
                raise ValidationError(_("Age has to be recorded!"))

    @api.depends('name')
    def _compute_capitalized_name(self):
        for rec in self:
            if rec.name:
                rec.capitalized_name=rec.name.upper()
            else:
                rec.capitalized_name=''

    @api.onchange('age')
    def _onchange_age(self):
        if self.age<= 10:
            self.is_Child =True
        else:
            self.is_Child =False