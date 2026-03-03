from django.db import models

# Create your models here.

# class employee_details(models.Model):
#     employeeID = models.AutoField(primary_key=True)   # Auto-increment ID
#     empployeeName = models.CharField(max_length=100)       # Employee Name
#     phoneNo = models.CharField(max_length=15)    # Phone Number
#     designation = models.CharField(max_length=50)        # Employee Post
#     emp_salary = models.DecimalField(max_digits=10, decimal_places=2)  # Employee Salary

#     class Meta:
#         db_table = "employee_details"  # Explicit table name

#     def __str__(self):
#         return f"{self.emp_id} - {self.name}"
