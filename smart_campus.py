import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

# -----------------------------
# CONFIGURATION
# -----------------------------
st.set_page_config(
    page_title="Smart Campus Information System",
    page_icon="🎓",
    layout="wide"
)

# -----------------------------
# TITLE
# -----------------------------
st.title("🎓 Smart Campus Information System")
st.markdown("### Complete Academic Management Solution")

# -----------------------------
# CSV FILE SETUP
# -----------------------------
CSV_FILE = "student_records.csv"

if not os.path.exists(CSV_FILE):
    df = pd.DataFrame(
        columns=["ID", "Name", "Course", "Marks", "Grade"]
    )
    df.to_csv(CSV_FILE, index=False)

# -----------------------------
# FUNCTIONS
# -----------------------------
def calculate_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"


def calculate_fee(course_fee, hostel_fee, transport_fee):
    return course_fee + hostel_fee + transport_fee


# -----------------------------
# CUSTOM EXCEPTION
# -----------------------------
class MissingFileOrFolderError(Exception):
    pass


def scan_directory(path):
    if not os.path.exists(path):
        raise MissingFileOrFolderError(
            "Directory does not exist!"
        )

    data = []

    for root, dirs, files in os.walk(path):
        for file in files:
            data.append(
                {
                    "Folder": root,
                    "File": file
                }
            )

    return pd.DataFrame(data)


# -----------------------------
# SIDEBAR
# -----------------------------
menu = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Grade Evaluation",
        "Course Enrollment",
        "Student Records",
        "Search & Sort IDs",
        "Fee Calculator",
        "File Records",
        "Directory Scanner",
        "Performance Analytics"
    ]
)

# -----------------------------
# DASHBOARD
# -----------------------------
if menu == "Dashboard":

    st.header("📊 Dashboard")

    df = pd.read_csv(CSV_FILE)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Total Students",
            len(df)
        )

    with col2:
        st.metric(
            "Courses Available",
            5
        )

    with col3:
        avg = (
            round(df["Marks"].mean(), 2)
            if len(df) > 0
            else 0
        )
        st.metric(
            "Average Marks",
            avg
        )

    st.success("Welcome to Smart Campus Information System")

# -----------------------------
# GRADE EVALUATION
# -----------------------------
elif menu == "Grade Evaluation":

    st.header("📝 Grade Evaluation")

    marks = st.number_input(
        "Enter Marks",
        min_value=0,
        max_value=100
    )

    if st.button("Evaluate Grade"):
        grade = calculate_grade(marks)

        st.success(
            f"Marks: {marks} | Grade: {grade}"
        )

# -----------------------------
# COURSE ENROLLMENT
# -----------------------------
elif menu == "Course Enrollment":

    st.header("📚 Course Enrollment")

    name = st.text_input("Student Name")

    course = st.selectbox(
        "Select Course",
        [
            "Python",
            "Data Science",
            "AI",
            "Web Development",
            "Cyber Security"
        ]
    )

    if st.button("Enroll"):

        if name:
            st.success(
                f"{name} enrolled in {course}"
            )
        else:
            st.error(
                "Enter student name"
            )

# -----------------------------
# STUDENT RECORDS
# -----------------------------
elif menu == "Student Records":

    st.header("👨‍🎓 Student Records")

    sid = st.number_input(
        "Student ID",
        min_value=1
    )

    name = st.text_input(
        "Student Name"
    )

    course = st.text_input(
        "Course"
    )

    marks = st.number_input(
        "Marks",
        min_value=0,
        max_value=100
    )

    if st.button("Save Record"):

        grade = calculate_grade(marks)

        new_record = pd.DataFrame(
            [[sid, name, course, marks, grade]],
            columns=[
                "ID",
                "Name",
                "Course",
                "Marks",
                "Grade"
            ]
        )

        df = pd.read_csv(CSV_FILE)

        df = pd.concat(
            [df, new_record],
            ignore_index=True
        )

        df.to_csv(
            CSV_FILE,
            index=False
        )

        st.success(
            "Record Saved Successfully!"
        )

    st.subheader("Current Records")

    df = pd.read_csv(CSV_FILE)

    st.dataframe(df)

# -----------------------------
# SEARCH & SORT
# -----------------------------
elif menu == "Search & Sort IDs":

    st.header("🔍 Search & Sort Student IDs")

    df = pd.read_csv(CSV_FILE)

    if len(df) == 0:
        st.warning(
            "No student records available."
        )

    else:

        search_id = st.number_input(
            "Search Student ID",
            min_value=1
        )

        if st.button("Search"):

            result = df[
                df["ID"] == search_id
            ]

            if len(result) > 0:
                st.dataframe(result)
            else:
                st.error(
                    "Student not found"
                )

        st.subheader(
            "Sorted Student IDs"
        )

        sorted_df = df.sort_values(
            by="ID"
        )

        st.dataframe(sorted_df)

# -----------------------------
# FEE CALCULATOR
# -----------------------------
elif menu == "Fee Calculator":

    st.header("💰 Fee Calculator")

    course_fee = st.number_input(
        "Course Fee",
        min_value=0
    )

    hostel_fee = st.number_input(
        "Hostel Fee",
        min_value=0
    )

    transport_fee = st.number_input(
        "Transport Fee",
        min_value=0
    )

    if st.button(
        "Calculate Total Fee"
    ):

        total = calculate_fee(
            course_fee,
            hostel_fee,
            transport_fee
        )

        st.success(
            f"Total Fee = ₹{total}"
        )

# -----------------------------
# FILE RECORDS
# -----------------------------
elif menu == "File Records":

    st.header(
        "📁 File-Based Academic Records"
    )

    df = pd.read_csv(CSV_FILE)

    st.dataframe(df)

    st.download_button(
        "Download CSV",
        df.to_csv(index=False),
        "student_records.csv",
        "text/csv"
    )

# -----------------------------
# DIRECTORY SCANNER
# -----------------------------
elif menu == "Directory Scanner":

    st.header(
        "📂 Directory Scanner"
    )

    path = st.text_input(
        "Enter Folder Path"
    )

    if st.button(
        "Scan Directory"
    ):

        try:

            result = scan_directory(
                path
            )

            st.success(
                "Directory Scanned Successfully"
            )

            st.dataframe(result)

        except MissingFileOrFolderError as e:

            st.error(
                f"Custom Exception: {e}"
            )

        except Exception as e:

            st.error(
                f"Error: {e}"
            )

# -----------------------------
# PERFORMANCE ANALYTICS
# -----------------------------
elif menu == "Performance Analytics":

    st.header(
        "📈 Performance Analytics"
    )

    df = pd.read_csv(CSV_FILE)

    if len(df) == 0:

        st.warning(
            "No records available."
        )

    else:

        st.subheader(
            "Statistical Analysis"
        )

        marks = np.array(
            df["Marks"]
        )

        st.write(
            f"Mean Marks: {np.mean(marks):.2f}"
        )

        st.write(
            f"Median Marks: {np.median(marks):.2f}"
        )

        st.write(
            f"Maximum Marks: {np.max(marks)}"
        )

        st.write(
            f"Minimum Marks: {np.min(marks)}"
        )

        st.subheader(
            "Marks Distribution"
        )

        fig, ax = plt.subplots(
            figsize=(8, 4)
        )

        ax.hist(
            marks,
            bins=10
        )

        ax.set_title(
            "Student Marks Distribution"
        )

        ax.set_xlabel(
            "Marks"
        )

        ax.set_ylabel(
            "Frequency"
        )

        st.pyplot(fig)

        st.subheader(
            "Grade Distribution"
        )

        grade_count = (
            df["Grade"]
            .value_counts()
        )

        fig2, ax2 = plt.subplots(
            figsize=(8, 4)
        )

        grade_count.plot(
            kind="bar",
            ax=ax2
        )

        ax2.set_title(
            "Grade Analysis"
        )

        st.pyplot(fig2)

# -----------------------------
# FOOTER
# -----------------------------
st.sidebar.markdown("---")
st.sidebar.info(
    "Smart Campus Information System\n\nLab Submission Project"
)
