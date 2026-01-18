from django.shortcuts import render
from django.contrib import messages
import pandas as pd

# Create your views here.

def form(request):
    
    return render(request,'index.html')

def result(request):
    file=pd.read_csv('students.csv')
    seat_no=int(request.POST['seat_no'])
    mother_name=request.POST['mother_name']

    student=file.loc[
        (file['seat_number']==seat_no) & (file['mother_name']==mother_name)
        
    ]

    if student.empty:
        messages.info(request,'No such record found')
        return render(request,'index.html')
    
    # name=student["student_name"]

    subjects=student[["maths_marks",
    "science_marks",
    "english_marks",
    "history_marks",
    "computer_marks"]]

    result=subjects.T
    result.index=result.index.str.replace('_marks','').str.capitalize()
    result.columns=['Marks_Obtained']
    result.index.name='Subject'


    
    return render(request,'result.html',{'result':result,
                                         'name':student["student_name"].iloc[0],
                                         "mother_name":mother_name,
                                         "seat_number":seat_no,
                                         "percentage" : student["percentage"].iloc[0],
                                         "Result": student["result"].iloc[0],
                                         "total_marks": student["Total_marks"].iloc[0],})
