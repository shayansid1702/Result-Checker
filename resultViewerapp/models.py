from django.db import models

<<<<<<< HEAD
# Create your models here.
=======
# Models are not used for result lookup (CSV-based), but kept here
# for future DB migration. Field names match PDF column headers.
# Currently unused — models were deleted in migration 0002_delete_student.py

# class Student(models.Model):
#     seat_no          = models.CharField("Seat No", max_length=20, unique=True)
#     name_of_student  = models.CharField("Name of Student", max_length=200)
#     mother_name      = models.CharField("Mother Name", max_length=200)
#     class Meta:
#         db_table = "students"
>>>>>>> 590f371 (change the columns name and functionalities)
