from django.shortcuts import render
from django.contrib import messages
import pandas as pd

<<<<<<< HEAD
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
=======
# ── PDF Column Name Constants (Single Source of Truth) ────────────────────────
# These match EXACTLY the headers in the AI & DS Sem V result sheet PDF.

COL_SEAT_NO         = "Seat No"
COL_NAME_OF_STUDENT = "Name of Student"
COL_MOTHER_NAME     = "Mother Name"

# Theory subjects
SUBJ_CN   = "Computer Networks"
SUBJ_WC   = "Web Computing"
SUBJ_AI   = "Artificial Intelligence"
SUBJ_DWM  = "Data Warehousing & Mining"
SUBJ_SAI  = "Statistics for Artificial Intelligence"

# Lab subjects
SUBJ_WCN_LAB = "Web Computing and Networks Lab"
SUBJ_AI_LAB  = "Artificial Intelligence Lab"
SUBJ_DWM_LAB = "Data Warehousing & Mining Lab"

# Project subjects
SUBJ_MP2A = "Mini Project 2-A"
SUBJ_MP2B = "Mini Project 2-B"

# Sub-column suffixes
SUB_IA     = "IA"
SUB_ESE    = "ESE"
SUB_TOTAL  = "Total"
SUB_GRADE  = "Grade"

# Summary columns
COL_TOTAL  = "Total"
COL_SGPA   = "SGPA(%)"
COL_RESULT = "Result"

# Subjects shown in the result table (theory + labs that have a Total column)
DISPLAY_SUBJECTS = [
    SUBJ_CN, SUBJ_WC, SUBJ_AI, SUBJ_DWM, SUBJ_SAI,
    SUBJ_WCN_LAB, SUBJ_AI_LAB, SUBJ_DWM_LAB,
    SUBJ_MP2A, SUBJ_MP2B,
]

# Required columns that must exist in the CSV
REQUIRED_COLUMNS = {
    COL_SEAT_NO,
    COL_NAME_OF_STUDENT,
    COL_MOTHER_NAME,
    f"{SUBJ_CN} — {SUB_TOTAL}",
    f"{SUBJ_WC} — {SUB_TOTAL}",
    f"{SUBJ_AI} — {SUB_TOTAL}",
    f"{SUBJ_DWM} — {SUB_TOTAL}",
    f"{SUBJ_SAI} — {SUB_TOTAL}",
    f"{SUBJ_WCN_LAB} — {SUB_TOTAL}",
    f"{SUBJ_AI_LAB} — {SUB_TOTAL}",
    f"{SUBJ_DWM_LAB} — {SUB_TOTAL}",
    f"{SUBJ_MP2A} — {SUB_TOTAL}",
    f"{SUBJ_MP2B} — {SUB_TOTAL}",
    COL_TOTAL,
    COL_SGPA,
    COL_RESULT,
}


def form(request):
    return render(request, 'index.html')


def read_csv(request, csv_path):
    """Read and validate the result CSV. Returns DataFrame or None on error."""
    try:
        df = pd.read_csv(csv_path)
    except FileNotFoundError:
        messages.error(request, 'CSV file not found.')
        return None
    except Exception:
        messages.error(request, 'An error occurred while reading the CSV file.')
        return None

    if not REQUIRED_COLUMNS.issubset(df.columns):
        missing = REQUIRED_COLUMNS - set(df.columns)
        messages.error(request, f'Wrong CSV file format. Missing columns: {missing}')
        return None

    return df


def result(request):
    if request.method == 'POST':
        csv_path = "result.csv"
        df = read_csv(request, csv_path)

        if df is None:
            return render(request, 'index.html')

        # ── Look up student by Seat No + Mother Name ──────────────────────────
        seat_no_input    = request.POST.get('seat_no', '').strip()
        mother_name_input = request.POST.get('mother_name', '').strip()

        # Seat No may be stored as int or string in CSV — compare as string
        student = df.loc[
            (df[COL_SEAT_NO].astype(str) == seat_no_input) &
            (df[COL_MOTHER_NAME].str.strip().str.lower() == mother_name_input.lower())
        ]

        if student.empty:
            messages.error(request, 'No such record found.')
            return render(request, 'index.html')

        row = student.iloc[0]

        # ── Build subject rows for the result table ───────────────────────────
        subject_rows = []
        for subj in DISPLAY_SUBJECTS:
            total_col = f"{subj} — {SUB_TOTAL}"
            grade_col = f"{subj} — {SUB_GRADE}"
            ia_col    = f"{subj} — {SUB_IA}"
            ese_col   = f"{subj} — {SUB_ESE}"

            total = row.get(total_col, "—")
            grade = row.get(grade_col, "—")
            ia    = row.get(ia_col, "—") if ia_col in df.columns else "—"
            ese   = row.get(ese_col, "—") if ese_col in df.columns else "—"

            subject_rows.append({
                'subject': subj,
                'ia':      ia,
                'ese':     ese,
                'total':   total,
                'grade':   grade,
            })

        return render(request, 'result.html', {
            'name':           row[COL_NAME_OF_STUDENT],
            'mother_name':    row[COL_MOTHER_NAME],
            'seat_no':        row[COL_SEAT_NO],
            'subject_rows':   subject_rows,
            'total':          row[COL_TOTAL],
            'sgpa':           row[COL_SGPA],
            'result_status':  row[COL_RESULT],
        })

    return render(request, 'index.html')
>>>>>>> 590f371 (change the columns name and functionalities)
