import streamlit as st
import pandas as pd

from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.units import inch

from io import BytesIO


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="AI Event Planner",
    page_icon="🎉",
    layout="wide"
)

# ---------------- DARK THEME ----------------

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #0b1020, #15132b);
    color: #f1f5f9;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

h1, h2, h3 {
    color: #c4b5fd !important;
}

p, label, span {
    color: #e2e8f0;
}

.stButton > button {
    background: linear-gradient(90deg, #7c3aed, #4f46e5);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px 20px;
    font-weight: bold;
}

.stButton > button:hover {
    background: #6d28d9;
    color: white;
    border: 1px solid #a78bfa;
}

[data-testid="stMetric"] {
    background-color: #1e293b;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #475569;
}

[data-testid="stExpander"] {
    background-color: #1e293b;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


st.title("🎉 AI Event Planner")
st.subheader("College Fest Planning System")

st.write("Plan your college fest, select clubs, manage events and track your budget.")


# ---------------- EVENT DATABASE ----------------

event_suggestions = {
    "Technical Club": [
        "Hackathon",
        "Coding Competition",
        "AI Project Expo",
        "Tech Quiz",
        "Paper Presentation"
    ],

    "Cultural Club": [
        "Dance Competition",
        "Singing Competition",
        "Drama",
        "Fashion Show",
        "Talent Show"
    ],

    "Sports Club": [
        "Cricket",
        "Volleyball",
        "Badminton",
        "Basketball",
        "Chess"
    ],

    "Arts Club": [
        "Painting Competition",
        "Drawing Competition",
        "Poster Making",
        "Mehendi Competition"
    ],

    "Music Club": [
        "Solo Singing",
        "Group Singing",
        "Musical Night",
        "Instrumental Performance"
    ],

    "Photography Club": [
        "Photography Contest",
        "Reel Making",
        "Photo Exhibition",
        "Short Film Contest"
    ],

    "Literary Club": [
        "Debate Competition",
        "Essay Writing",
        "Creative Writing",
        "Quiz Competition"
    ]
}


# Extra smart suggestions for each club

extra_suggestions = {
    "Technical Club": [
        "Web Development Challenge",
        "Robotics Workshop",
        "Debugging Contest"
    ],

    "Cultural Club": [
        "Traditional Day",
        "Mime Competition",
        "Group Performance"
    ],

    "Sports Club": [
        "Throwball",
        "Tug of War",
        "Athletics"
    ],

    "Arts Club": [
        "Craft Competition",
        "Face Painting",
        "Best Out of Waste"
    ],

    "Music Club": [
        "Duet Singing",
        "Battle of Bands",
        "Music Quiz"
    ],

    "Photography Club": [
        "Mobile Photography",
        "Nature Photography",
        "Photography Workshop"
    ],

    "Literary Club": [
        "Story Writing",
        "Poetry Competition",
        "Extempore"
    ]
}


# ---------------- SESSION STATE ----------------

if "submitted" not in st.session_state:
    st.session_state.submitted = False

if "suggestions_generated" not in st.session_state:
    st.session_state.suggestions_generated = False

if "fest_details" not in st.session_state:
    st.session_state.fest_details = {}


# ---------------- EVENT DETAILS FORM ----------------

st.header("📝 Enter Fest Details")

with st.form("event_form"):

    fest_name = st.text_input(
        "Fest Name",
        placeholder="Enter your college fest name"
    )

    budget = st.number_input(
        "Budget (₹)",
        min_value=1000,
        value=50000,
        step=1000
    )

    days = st.number_input(
        "Number of Days",
        min_value=1,
        value=2
    )

    participants = st.number_input(
        "Expected Participants",
        min_value=1,
        value=300
    )

    clubs = st.multiselect(
        "Select Clubs",
        list(event_suggestions.keys())
    )

    submit = st.form_submit_button(
        "Submit Event Details"
    )

    if submit:

        if not fest_name.strip():
            st.error("Please enter the Fest Name.")

        elif not clubs:
            st.error("Please select at least one club.")

        else:
            st.session_state.fest_details = {
                "fest_name": fest_name,
                "budget": budget,
                "days": days,
                "participants": participants,
                "clubs": clubs
            }

            st.session_state.submitted = True
            st.session_state.suggestions_generated = False

            st.success("Event Details Submitted Successfully!")


# ---------------- DISPLAY EVENT DETAILS ----------------

if st.session_state.submitted:

    details = st.session_state.fest_details

    st.divider()

    st.header("📋 Fest Details")

    col1, col2 = st.columns(2)

    with col1:
        st.write("**Fest Name:**", details["fest_name"])
        st.write("**Budget:** ₹", f"{details['budget']:,}")

    with col2:
        st.write("**Duration:**", details["days"], "Days")
        st.write("**Participants:**", details["participants"])

    st.write("**Selected Clubs:**", ", ".join(details["clubs"]))


    # ---------------- SELECT EVENTS ----------------

    st.divider()

    st.header("🎯 Select Your Club Events")

    st.write(
        "Choose the events you want to conduct. "
        "These events will appear only once in Selected Club Events."
    )

    selected_events = {}

    for club in details["clubs"]:

        selected_events[club] = st.multiselect(
            f"Select events for {club}",
            options=event_suggestions[club],
            key=f"selected_{club}"
        )


    # ---------------- SMART EVENT SUGGESTIONS ----------------

    st.divider()

    st.header("🤖 Smart Event Suggestions")

    if st.button("Generate Event Suggestions"):

        st.session_state.suggestions_generated = True

    if st.session_state.suggestions_generated:

        st.success("Smart Event Suggestions Generated Successfully!")

        budget_value = details["budget"]
        participant_count = details["participants"]

        # Collect all events selected by the user
        all_selected_events = set()

        for club in details["clubs"]:
            for event in selected_events[club]:
                all_selected_events.add(event.strip().lower())

        # Prevent duplicate suggestions across clubs
        globally_suggested = set()

        for club in details["clubs"]:

            st.subheader(f"🎪 {club}")

            suggestions = []

            # Add normal suggestions
            suggestions.extend(event_suggestions[club])

            # Add extra suggestions
            suggestions.extend(extra_suggestions[club])

            # Budget-based suggestions
            if budget_value >= 50000:
                suggestions.append("Grand Finale Event")
            else:
                suggestions.append("Mini Talent Showcase")

            # Participant-based suggestions
            if participant_count >= 300:
                suggestions.append("Group Competition")
            else:
                suggestions.append("Individual Competition")

            # Remove duplicate events
            suggestions = list(dict.fromkeys(suggestions))

            # Remove events already selected by the user
            suggestions = [
                event for event in suggestions
                if event.strip().lower() not in all_selected_events
            ]

            # Remove suggestions already shown under another club
            final_suggestions = []

            for event in suggestions:

                event_key = event.strip().lower()

                if event_key not in globally_suggested:
                    final_suggestions.append(event)
                    globally_suggested.add(event_key)

            if final_suggestions:

                for event in final_suggestions:
                    st.write("💡", event)

            else:
                st.info("No new suggestions available for this club.")


    # ---------------- SELECTED CLUB EVENTS ----------------

    st.divider()

    st.header("✅ Selected Club Events")

    any_selected = False

    for club in details["clubs"]:

        with st.expander(club):

            if selected_events[club]:

                any_selected = True

                # Display each selected event only once
                unique_selected = list(
                    dict.fromkeys(selected_events[club])
                )

                for event in unique_selected:
                    st.write("🎉", event)

            else:
                st.info("No events selected for this club.")

    if not any_selected:
        st.warning("You have not selected any club events yet.")


    # ---------------- BUDGET PLANNER ----------------

    st.divider()

    st.header("💰 Budget Planner")

    budget_allocation = {
        "Decoration": 20,
        "Food": 30,
        "Prizes": 20,
        "Marketing": 10,
        "Management": 20
    }

    budget_data = []

    for category, percentage in budget_allocation.items():

        amount = details["budget"] * percentage / 100

        budget_data.append({
            "Category": category,
            "Percentage": f"{percentage}%",
            "Amount (₹)": amount
        })

    budget_df = pd.DataFrame(budget_data)

    st.subheader("📊 Budget Distribution")

    st.bar_chart(
        budget_df.set_index("Category")["Amount (₹)"],
        horizontal=True
    )

    st.subheader("Budget Breakdown")

    display_df = budget_df.copy()

    display_df["Amount (₹)"] = display_df["Amount (₹)"].apply(
        lambda x: f"₹{x:,.0f}"
    )

    st.dataframe(
        display_df,
        use_container_width=True,
        hide_index=True
    )

    allocated_budget = sum(
        row["Amount (₹)"] for row in budget_data
    )

    remaining_budget = details["budget"] - allocated_budget

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Budget",
        f"₹{details['budget']:,}"
    )

    col2.metric(
        "Allocated Budget",
        f"₹{allocated_budget:,.0f}"
    )

    col3.metric(
        "Remaining Budget",
        f"₹{remaining_budget:,.0f}"
    )


    # ---------------- SMART RECOMMENDATIONS ----------------

    st.divider()

    st.header("💡 Smart Recommendations")

    if details["budget"] >= 100000:
        st.success(
            "Your budget is suitable for large-scale college fest events."
        )

    elif details["budget"] >= 50000:
        st.info(
            "Plan a balanced fest with cultural, technical and sports events."
        )

    else:
        st.warning(
            "Focus on low-cost events and use available college resources."
        )

    if details["participants"] >= 500:
        st.write(
            "👥 Arrange additional volunteers and proper crowd management."
        )
    else:
        st.write(
            "👥 A small volunteer team may be sufficient for event coordination."
        )

    if details["days"] >= 3:
        st.write(
            "📅 Distribute events across different days to avoid scheduling conflicts."
        )
    else:
        st.write(
            "📅 Prepare a clear timetable to complete all events on time."
        )



# ---------------- PROFESSIONAL PDF REPORT ----------------

st.divider()
st.header("📄 Download Professional Fest Report")

def create_pdf():

    details = st.session_state.get("fest_details")

    if not details:
        st.error("Please submit Fest Details first.")
        return None

    buffer = BytesIO()
    pdf = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        rightMargin=40,
        leftMargin=40,
        topMargin=65,
        bottomMargin=45
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "CustomTitle",
        parent=styles["Title"],
        fontSize=23,
        textColor=colors.HexColor("#4338CA"),
        alignment=1,
        spaceAfter=12
    )

    heading_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        fontSize=14,
        textColor=colors.HexColor("#4338CA"),
        spaceBefore=15,
        spaceAfter=10
    )

    normal_style = ParagraphStyle(
        "CustomNormal",
        parent=styles["Normal"],
        fontSize=10,
        leading=16
    )

    content = []

    # TITLE

    content.append(
        Paragraph("COLLEGE FEST REPORT", title_style)
    )

    content.append(
        Paragraph(
            "AI Event Planner | Event Management Report",
            normal_style
        )
    )

    content.append(Spacer(1, 20))

    # FEST DETAILS

    content.append(
        Paragraph("1. FEST DETAILS", heading_style)
    )

    details_data = [
        ["Fest Name", str(details["fest_name"])],
        ["Total Budget", f"Rs. {details['budget']:,}"],
        ["Duration", f"{details['days']} Days"],
        ["Participants", str(details["participants"])],
        ["Selected Clubs", ", ".join(details["clubs"])]
    ]

    details_table = Table(
        details_data,
        colWidths=[140, 350]
    )

    details_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1),
         colors.HexColor("#E0E7FF")),
        ("TEXTCOLOR", (0, 0), (-1, -1),
         colors.HexColor("#1E293B")),
        ("GRID", (0, 0), (-1, -1), 0.5,
         colors.HexColor("#CBD5E1")),
        ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
        ("PADDING", (0, 0), (-1, -1), 9),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE")
    ]))

    content.append(details_table)

    # SELECTED EVENTS

    content.append(
        Paragraph("2. SELECTED CLUB EVENTS", heading_style)
    )

    event_data = [["Club Name", "Selected Events"]]

    for club in details["clubs"]:

        unique_events = list(
            dict.fromkeys(selected_events[club])
        )

        event_text = (
            ", ".join(unique_events)
            if unique_events
            else "No events selected"
        )

        event_data.append([
            club,
            Paragraph(event_text, normal_style)
        ])

    event_table = Table(
        event_data,
        colWidths=[140, 350]
    )

    event_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0),
         colors.HexColor("#4338CA")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("GRID", (0, 0), (-1, -1), 0.5,
         colors.HexColor("#CBD5E1")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [colors.white, colors.HexColor("#F1F5F9")]),
        ("PADDING", (0, 0), (-1, -1), 9),
        ("VALIGN", (0, 0), (-1, -1), "TOP")
    ]))

    content.append(event_table)

    # BUDGET DETAILS

    content.append(
        Paragraph("3. BUDGET BREAKDOWN", heading_style)
    )

    budget_table_data = [
        ["Category", "Percentage", "Amount"]
    ]

    for row in budget_data:

        budget_table_data.append([
            row["Category"],
            row["Percentage"],
            f"Rs. {row['Amount (₹)']:,.0f}"
        ])

    budget_table = Table(
        budget_table_data,
        colWidths=[180, 130, 180]
    )

    budget_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0),
         colors.HexColor("#4338CA")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("GRID", (0, 0), (-1, -1), 0.5,
         colors.HexColor("#CBD5E1")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [colors.white, colors.HexColor("#F1F5F9")]),
        ("PADDING", (0, 0), (-1, -1), 9)
    ]))

    content.append(budget_table)

    # BUDGET SUMMARY

    allocated = sum(
        row["Amount (₹)"] for row in budget_data
    )

    remaining = details["budget"] - allocated

    content.append(
        Paragraph("4. BUDGET SUMMARY", heading_style)
    )

    summary_data = [
        ["Total Budget", f"Rs. {details['budget']:,.0f}"],
        ["Allocated Budget", f"Rs. {allocated:,.0f}"],
        ["Remaining Budget", f"Rs. {remaining:,.0f}"]
    ]

    summary_table = Table(
        summary_data,
        colWidths=[240, 250]
    )

    summary_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1),
         colors.HexColor("#E0E7FF")),
        ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
        ("TEXTCOLOR", (0, 0), (-1, -1),
         colors.HexColor("#1E293B")),
        ("GRID", (0, 0), (-1, -1), 0.5,
         colors.HexColor("#CBD5E1")),
        ("PADDING", (0, 0), (-1, -1), 10)
    ]))

    content.append(summary_table)

    # FOOTER

    def add_footer(canvas, doc):

        canvas.saveState()

        canvas.setStrokeColor(
            colors.HexColor("#4338CA")
        )

        canvas.line(40, 32, 570, 32)

        canvas.setFont("Helvetica", 8)

        canvas.setFillColor(
            colors.HexColor("#64748B")
        )

        canvas.drawString(
            40, 20, "AI Event Planner - College Fest Report"
        )

        canvas.drawRightString(
            570, 20, f"Page {doc.page}"
        )

        canvas.restoreState()

    pdf.build(
        content,
        onFirstPage=add_footer,
        onLaterPages=add_footer
    )

    buffer.seek(0)

    return buffer


if st.session_state.get("fest_details"):

    st.divider()

    st.header("📄 Download Professional Fest Report")

    pdf_file = create_pdf()

    if pdf_file:
        st.download_button(
            label="📥 Download Professional Fest Report",
            data=pdf_file,
            file_name="College_Fest_Report.pdf",
            mime="application/pdf"
        )

