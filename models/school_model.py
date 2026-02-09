from odoo import models, fields, api

class School(models.Model):
    _name = "school.management"
    _description = "School Student"

    name = fields.Char(string="Student name")
    age = fields.Integer(string="Student Age")
    state = fields.Selection(
        [('new', 'New'), ('active', 'Active')],
        default='new'
    )

    active_student_count=fields.Integer(
        compute='_comput_active_student_count'
    )
    
    def _comput_active_student_count(self):
        for rec in self:
            rec.active_student_count=self.search_count(
                [
                    ('state','=','active')
                    
                ]
            )
    
    @api.model
    def create(self, vals):
        print('create done')
        return super().create(vals)

    def write(self, vals):
        print('update done')
        return super().write(vals)

    def unlink(self):
        print('delete done')
        return super().unlink()
    
    
    def duplicate_student(self):
        for student in self:
            student.copy({
                'name': student.name + ' (Copy)'
            })
            
    def activate_selected_students(self):
        students = self.env['school.management'].browse(self.ids)
        students.write({'state': 'active'})
        
        
    def show_active_students(self):
        # هنا نبحث عن كل الطلاب الذين حالتهم 'active'
        active_students = self.search([('state', '=', 'active')])
        
        # نطبع النتائج في الـ server log
        print("Active Students:")
        for student in active_students:
            print(f"{student.name} - {student.age} years old")
        
        # يمكن تعديل هذا الزر ليعيد action يعرض الطلاب في view
        return True
    
    #Searchable non-stored fields and force saving
    
    is_adult = fields.Boolean(
        string="Is Adult",
        compute="_compute_is_adult",
        search="_search_is_adult"  # دالة البحث
    )

    @api.depends('age')
    def _compute_is_adult(self):
        for student in self:
            student.is_adult = student.age >= 18

    # دالة البحث لتسمح بالفلترة عن طريق is_adult
    def _search_is_adult(self, operator, value):
        # نبحث حسب العمر لأنه هو اللي يحدد الكبار
        if operator in ['=', '!=']:
            domain = [('age', '>=', 18)] if value else [('age', '<', 18)]
            if operator == '!=':
                domain = [('age', '<', 18)] if value else [('age', '>=', 18)]
            return domain
        return []

