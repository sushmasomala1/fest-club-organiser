
import streamlit as st
import pandas as pd
from io import BytesIO

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from reportlab.lib.styles import getSampleStyleSheet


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
    st.session_state["total_budget"] = budget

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
st.header("💰 Custom Budget Planner")
total_budget = st.session_state.get("total_budget", 0)


st.write(f"Total Available Budget: ₹{total_budget:,.0f}")
st.write("Allocate your budget for each category.")

decoration = st.number_input(
    "Decoration Budget (₹)",
    min_value=0,
    value=int(total_budget * 0.20),
    step=500
)

food = st.number_input(
    "Food Budget (₹)",
    min_value=0,
    value=int(total_budget * 0.30),
    step=500
)

prizes = st.number_input(
    "Prizes Budget (₹)",
    min_value=0,
    value=int(total_budget * 0.20),
    step=500
)

marketing = st.number_input(
    "Marketing Budget (₹)",
    min_value=0,
    value=int(total_budget * 0.10),
    step=500
)

management = st.number_input(
    "Management Budget (₹)",
    min_value=0,
    value=int(total_budget * 0.20),
    step=500
)

budget_data = []

allocations = {
    "Decoration": decoration,
    "Food": food,
    "Prizes": prizes,
    "Marketing": marketing,
    "Management": management
}

allocated_budget = sum(allocations.values())

for category, amount in allocations.items():
    percentage = (
        amount / total_budget * 100
        if total_budget > 0 else 0
    )

    budget_data.append({
        "Category": category,
        "Percentage": f"{percentage:.1f}%",
        "Amount (₹)": amount
    })

if allocated_budget > total_budget:

    st.error("Allocated budget exceeds your total budget!")

else:

    remaining_budget = total_budget - allocated_budget

    st.subheader("📊 Budget Distribution")

    chart_df = pd.DataFrame(
        budget_data
    )

    st.bar_chart(
        chart_df.set_index("Category")["Amount (₹)"],
        horizontal=True
    )

    st.subheader("Budget Breakdown")

    display_df = chart_df.copy()

    display_df["Amount (₹)"] = display_df["Amount (₹)"].apply(
        lambda x: f"₹{x:,.0f}"
    )

    st.dataframe(
        display_df,
        use_container_width=True,
        hide_index=True
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Budget",
        f"₹{total_budget:,.0f}"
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


    # ---------------- PDF REPORT ----------------

    st.divider()

    st.header("📄 Download Fest Report")

    def create_pdf():

        buffer = BytesIO()

        pdf = SimpleDocTemplate(
            buffer,
            pagesize=letter
        )

        styles = getSampleStyleSheet()

        content = []

        content.append(
            Paragraph("AI EVENT PLANNER REPORT", styles["Title"])
        )

        content.append(Spacer(1, 20))

        content.append(
            Paragraph(
                f"<b>Fest Name:</b> {details['fest_name']}",
                styles["Normal"]
            )
        )

        content.append(
            Paragraph(
                f"<b>Budget:</b> Rs. {details['budget']:,}",
                styles["Normal"]
            )
        )

        content.append(
            Paragraph(
                f"<b>Duration:</b> {details['days']} Days",
                styles["Normal"]
            )
        )

        content.append(
            Paragraph(
                f"<b>Participants:</b> {details['participants']}",
                styles["Normal"]
            )
        )

        content.append(Spacer(1, 15))

        content.append(
            Paragraph("Selected Club Events", styles["Heading2"])
        )

        for club in details["clubs"]:

            content.append(
                Paragraph(f"<b>{club}</b>", styles["Normal"])
            )

            unique_events = list(
                dict.fromkeys(selected_events[club])
            )

            if unique_events:
                for event in unique_events:
                    content.append(
                        Paragraph(f"- {event}", styles["Normal"])
                    )
            else:
                content.append(
                    Paragraph("No events selected", styles["Normal"])
                )

            content.append(Spacer(1, 8))

        content.append(
            Paragraph("Budget Breakdown", styles["Heading2"])
        )

        table_data = [
            ["Category", "Percentage", "Amount"]
        ]

        for row in budget_data:
            table_data.append([
                row["Category"],
                row["Percentage"],
                f"Rs. {row['Amount (₹)']:,.0f}"
            ])

        budget_table = Table(table_data)

        budget_table.setStyle(
            TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.lightblue),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.black),
                ("GRID", (0, 0), (-1, -1), 1, colors.grey),
                ("PADDING", (0, 0), (-1, -1), 8),
            ])
        )

        content.append(budget_table)

        content.append(Spacer(1, 15))

        content.append(
            Paragraph(
                f"<b>Total Budget:</b> Rs. {details['budget']:,}",
                styles["Normal"]
            )
        )

        content.append(
            Paragraph(
                f"<b>Remaining Budget:</b> Rs. {remaining_budget:,.0f}",
                styles["Normal"]
            )
        )

        pdf.build(content)

        buffer.seek(0)

        return buffer

    pdf_file = create_pdf()

    st.download_button(
        label="📥 Download PDF Report",
        data=pdf_file,
        file_name="College_Fest_Report.pdf",
        mime="application/pdf"
    )

    st.success("Your Fest Planner is Ready! 🎉")
