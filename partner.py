from odoo import api, fields, models, _

class Partner(models.Model):
    _name = "res.partner"
    _inherit = "res.partner"

    is_instructor = fields.Boolean(string="Is Instructor")

    @api.model
    def default_get(self, fields_list):
        # 1. Ambil semua nilai default bawaan form Odoo
        res = super().default_get(fields_list)
        
        # 2. Jika user datang dari menu yang context 'default_is_instructor'-nya True
        if self.env.context.get('default_is_instructor'):
            
            # 3. Cari tag yang namanya persis 'Instruktur' di database
            tag_instruktur = self.env['res.partner.category'].search([('name', '=', 'Instruktur')], limit=1)
            
            # 4. Jika ketemu, masukkan ID-nya ke dalam default kolom Tags (category_id)
            if tag_instruktur:
                res['category_id'] = [tag_instruktur.id]
                
        return res
