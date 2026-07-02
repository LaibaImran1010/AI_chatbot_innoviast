import streamlit as st

# Build the Streamlit Web Interface UI
st.title("🎓 Superior University Student Helpdesk")
st.write("Innoviast Internship AI Project — Built by Laiba Imran ")

# Initialize chat session history
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Welcome to the Superior University Helpdesk! I am your student support bot. I can assist you with your campus queries, admissions, fees, grading systems, probation rules, or academic policies. How can I help you today?"}]

# Render previous chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Handle user input query
if user_query := st.chat_input("Ask about registration, grading scales, probation rules, fee structures, or 3U1M..."):
    st.session_state.messages.append({"role": "user", "content": user_query})
    with st.chat_message("user"):
        st.write(user_query)

    query_lower = user_query.lower()

    # 🏢 List of safe university/campus keyword patterns to allow validation matching
    safe_campus_topics = [
        "register", "registration", "enroll", "library", "book", "deadline", "last date", "drop",
        "gpa", "cgpa", "grade", "grading", "marks", "percentage", "attendance", "policy", "probation",
        "warning", "dismissal", "admission", "apply", "fee", "voucher", "challan", "scholarship",
        "financial aid", "3u1m", "framework", "campus", "location", "address", "hostel", "accommodation",
        "lms", "portal", "password", "login", "course", "degree", "program", "helpdesk", "student"
    ]

    # 🛑 1. Irrelevant Subject/Topic Guardrail Engine
    # Checks if the query contains ANY valid university terms. If none are found, it triggers the irrelevant error.
    if not any(topic in query_lower for topic in safe_campus_topics):
        response_text = "⚠️ This question is irrelevant to the subject matter of this helpdesk. Please ask an official university or campus-related question."
    
    # 🏢 2. Expanded Campus Knowledge Base Simulation
    elif "register" in query_lower or "registration" in query_lower or "enroll" in query_lower:
        response_text = "To register for your courses, log into your Superior Student Portal account, navigate to the 'Course Enrollment' tab, select your required semester modules, and click submit. Make sure to clear your outstanding dues first!"
        
    elif "library" in query_lower or "book" in query_lower:
        response_text = "The Central Campus Library is located in Block C. It offers comprehensive physical and digital academic databases and is open Monday to Friday from 8:00 AM to 8:00 PM, and Saturdays from 9:00 AM to 4:00 PM."
        
    elif "deadline" in query_lower or "last date" in query_lower or "drop" in query_lower:
        response_text = "The official deadline to add or drop courses for the current semester is Friday at 4:00 PM. No late submissions or manual enrollment requests will be processed by the registrar office."
        
    elif "grading" in query_lower or "grade" in query_lower or "marks" in query_lower or "percentage" in query_lower:
        response_text = "Superior University follows a absolute grading framework on a 4.00 GPA scale. Outstanding scores (85-100%) receive an 'A' grade (4.00 GP). The minimum passing grade is 'D' (50-54% / 1.00 GP). Any score below 50% results in an 'F' grade (0.00 GP)."

    elif "probation" in query_lower or "warning" in query_lower or "dismissal" in query_lower:
        response_text = "Academic Probation rules specify that if a student's CGPA falls below 2.00, an academic warning is issued. If a student receives an SGPA below 1.00 in their first semester, immediate dismissal applies. Accumulating a third probation after relegation leads to expulsion."

    elif "gpa" in query_lower or "attendance" in query_lower or "policy" in query_lower:
        response_text = "Superior University academic policy enforces a strict minimum of 75% attendance to sit for final examinations. Additionally, an SGPA of 3.50 or higher is required to qualify for the Dean's List."

    elif "admission" in query_lower or "apply" in query_lower:
        response_text = "Admissions for academic sessions are open. You can apply online by completing the registration form at superior.edu.pk, or visit the main campus reception counters for personalized career counseling."

    elif "fee" in query_lower or "voucher" in query_lower or "challan" in query_lower:
        response_text = "Your official fee structure and challan vouchers are visible inside your student portal. Payments can be submitted directly on-campus at the accounts office or at any designated partner bank branch nationwide."

    elif "scholarship" in query_lower or "financial aid" in query_lower:
        response_text = "Superior University provides comprehensive merit-based scholarships based on your academic track record (3.50+ CGPA required for fee reduction tiers), as well as need-based financial aid through the Financial Aid Office."

    elif "3u1m" in query_lower or "framework" in query_lower:
        response_text = "Our unique 3U1M framework stands for 3 Years of intensive Academic Classroom Grounding followed by 1 Year of real-world Streamlined Industry/Market Experience or Entrepreneurial incubation to optimize graduate employability."

    elif "hostel" in query_lower or "accommodation" in query_lower:
        response_text = "Superior University offers separate, secure hostel accommodation facilities for both male and female outstation students. Spaces are allocated on a first-come, first-served basis. Contact the Warden's Office for booking details."

    elif "lms" in query_lower or "portal" in query_lower or "password" in query_lower:
        response_text = "For Learning Management System (LMS) or Student Portal login issues, please use the 'Forgot Password' recovery window link or visit the campus IT Support Helpdesk in Block B for account verification."

    elif "campus" in query_lower or "location" in query_lower or "address" in query_lower:
        response_text = "The Main Campus is located at 17-KM Raiwind Road, Lahore. The City Campus is located at 22-A, Block E-2, Gulberg 3, Lahore. Operating hours are from 8:00 AM to 4:00 PM."

    else:
        # Fallback security message
        response_text = "⚠️ This question is irrelevant to the subject matter of this helpdesk. Please ask an official university or campus-related question."

    # Render and save the final response
    st.session_state.messages.append({"role": "assistant", "content": response_text})
    with st.chat_message("assistant"):
        st.write(response_text)