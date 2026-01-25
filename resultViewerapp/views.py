from django.shortcuts import render
from django.contrib import messages
import pandas as pd

# Create your views here.

def form(request):
    
    return render(request,'index.html')

def read_csv(request,csv_path):
    try:
        file=pd.read_csv(csv_path)
        
    except FileNotFoundError:
        messages.info(request,'CSV file not found.')
        return None
    except Exception :
        messages.info(request,'An error occurred while reading the CSV file.')
        return None
    
    excepted_columns={'seatno','student_name','mother_name','Maths1_external_marks','Maths1_internal_marks','Maths1_total','BEE_external_marks','BEE_internal_marks','BEE_total','Mechanics_external_marks','Mechanics_internal_marks','Mechanics_total','Physics1_external_marks','Physics1_internal_marks','Physics1_total','Chemistry1_external_marks','Chemistry1_internal_marks','Chemistry1_total','Total_marks_obtained','Total_marks','percentage','Result'}
    
    if not excepted_columns.issubset(file.columns):
        messages.info(request,"Wrong CSV file format")
        return None
    
    return file

def result(request):
    if request.method == 'POST':
        csv_path="result.csv"
        file=read_csv(request,csv_path)

        if file is None:
            return render(request,'index.html')  # This condition is wrriten to show the error messages on index page
        
        seat_no=int(request.POST['seat_no'])
        mother_name=request.POST['mother_name']

        student=file.loc[
            (file['seatno']==seat_no) & (file['mother_name']==mother_name)
        ]

        if student.empty:
            messages.info(request,'No such record found')
            return render(request,'index.html')
        
        subjects=student[["Maths1_total",
        "BEE_total",
        "Mechanics_total",
        "Physics1_total",
        "Chemistry1_total",
        ]]

        result=subjects.T
        result.index=result.index.str.replace('_total','').str.capitalize()
        result.columns=['Marks_Obtained']
        result.index.name='Subject'


        
        return render(request,'result.html',{'result':result,
                                            'name':student["student_name"].iloc[0],
                                            "mother_name":mother_name,
                                            "seat_number":seat_no,
                                            "percentage" : student["percentage"].iloc[0],
                                            "Result": student["Result"].iloc[0],
                                            "total_marks": student["Total_marks"].iloc[0],})
