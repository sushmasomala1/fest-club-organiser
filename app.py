
import streamlit as st
import pandas as pd
from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="AI Event Planner",
    page_icon="🎉",
    layout="wide"
)

st.title("🎉 AI Event Planner")
st.subheader("College Fest Planning System")

st.write(
    "Plan your college fest, select clubs, "
    "get smart event suggestions and manage budget."
)

# ---------------- EVENT SUGGESTIONS ----------------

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

# ---------------- SESSION STATE ----------------

if "submitted" not in st.session_state:
    st.session_state.submitted = False

# ---------------- FEST DETAILS ----------------

st.header("1. Fest Details")

with st.form("event_form"):

    fest_name = st.text_input(
        "Fest Name",
        placeholder="Enter your fest name"
    )

    budget = st.number_input(
        "Total Budget (₹)",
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

    st.subheader("🎯 Select Clubs")

    clubs = st.multiselect(
        "Choose participating clubs",
        list(event_suggestions.keys())
    )

    submit = st.form_submit_button(
        "Submit Event Details"
    )

if submit:

    if not fest_name.strip():
        st.error("Please enter Fest Name.")

    elif not clubs:
        st.error("Please select at least one club.")

    else:

        st.session_state.submitted = True
        st.session_state.fest_name = fest_name
        st.session_state.budget = budget
        st.session_state.days = days
        st.session_state.participants = participants
        st.session_state.clubs = clubs

        st.success("Event Details Submitted Successfully!")

# ---------------- EVENT DASHBOARD ----------------

if st.session_state.submitted:

    fest_name = st.session_state.fest_name
    budget = st.session_state.budget
    days = st.session_state.days
    participants = st.session_state.participants
    clubs = st.session_state.clubs

    st.header("2. Event Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Budget", f"₹{budget:,}")
    col2.metric("Fest Duration", f"{days} Days")
    col3.metric("Participants", participants)

    st.write("**Fest Name:**", fest_name)

    st.write("**Selected Clubs:**")

    for club in clubs:
        st.write("✅", club)

    # ---------------- SMART AI SUGGESTIONS ----------------

    st.header("3. 🤖 Smart Event Suggestions")

    st.write(
        "Get personalized event recommendations "
        "based on your budget, participants and clubs."
    )

    if st.button("Generate Event Suggestions"):

        st.session_state.show_suggestions = True

    
if st.session_state.get("show_suggestions", False):

    for club in clubs:

        st.subheader("🎯 " + club)

        suggestions = event_suggestions[club].copy()

        if club == "Technical Club":

            if budget >= 50000:
                suggestions.extend([
                    "National Level Hackathon",
                    "AI Innovation Challenge",
                    "Robotics Workshop"
                ])

            else:
                suggestions.extend([
                    "Mini Coding Workshop",
                    "Tech Quiz"
                ])

        elif club == "Cultural Club":

            suggestions.extend([
                "Grand Cultural Fest",
                "Traditional Dress Competition",
                "Flash Mob"
            ])

        elif club == "Sports Club":

            suggestions.extend([
                "Inter-College Sports Tournament",
                "Tug of War",
                "Kho-Kho"
            ])

        elif club == "Music Club":

            suggestions.extend([
                "Grand Musical Night",
                "Battle of Bands",
                "Antakshari"
            ])

        elif club == "Arts Club":

            suggestions.extend([
                "Face Painting",
                "Craft Competition",
                "Canvas Art Contest"
            ])

        elif club == "Photography Club":

            suggestions.extend([
                "Nature Photography",
                "Photo Walk",
                "Mobile Photography Challenge"
            ])

        elif club == "Literary Club":

            suggestions.extend([
                "Poetry Slam",
                "Storytelling",
                "Extempore"
            ])

        # Remove duplicate events
        suggestions = list(dict.fromkeys(suggestions))

        # Show suggestions
        for event in suggestions:
            st.write("🎉", event)

    st.success("Event Suggestions Generated Successfully!")


    # ---------------- SELECTED CLUB EVENTS ----------------

    st.header("4. Selected Club Events")

    for club in clubs:

        with st.expander("📌 " + club):

            for event in event_suggestions[club]:
                st.write("🎯", event)

    # ---------------- BUDGET PLANNER ----------------

    st.header("5. 💰 Budget Planner")

    st.write(
        "Your total fest budget is distributed "
        "among different categories."
    )

    decoration = budget * 0.20
    food = budget * 0.30
    prizes = budget * 0.20
    marketing = budget * 0.10
    management = budget * 0.20

    budget_data = pd.DataFrame({
        "Category": [
            "Decoration",
            "Food",
            "Prizes",
            "Marketing",
            "Management"
        ],

        "Amount": [
            decoration,
            food,
            prizes,
            marketing,
            management
        ]
    })

    st.subheader("Budget Allocation")

    st.dataframe(
        budget_data,
        use_container_width=True,
        hide_index=True
    )

    # ---------------- BUDGET VISUALIZATION ----------------

    st.subheader("📊 Budget Visualization")

    st.bar_chart(
        budget_data,
        x="Category",
        y="Amount",
        horizontal=True,
        color="#4CAF50"
    )

    # ---------------- BUDGET SUMMARY ----------------

    allocated = int(budget_data["Amount"].sum())
    remaining = budget - allocated

    st.subheader("💰 Budget Summary")

    col1, col2 = st.columns(2)

    col1.metric(
        "Allocated Budget",
        f"₹{allocated:,.0f}"
    )

    col2.metric(
        "Remaining Budget",
        f"₹{remaining:,.0f}"
    )

    if remaining == 0:
        st.success("Your budget is fully allocated!")

    # ---------------- SMART RECOMMENDATIONS ----------------

    st.header("6. 💡 Smart Recommendations")

    st.write(
        "Recommendations based on your budget "
        "and expected participants:"
    )

    if budget <= 20000:

        st.info(
            "Recommended: Small-scale competitions, "
            "workshops and indoor activities."
        )

    elif budget <= 50000:

        st.info(
            "Recommended: Hackathons, cultural events "
            "and sports competitions."
        )

    else:

        st.info(
            "Recommended: Grand events, project expos "
            "and musical nights."
        )

    if participants <= 100:

        st.write("👥 Small group events are suitable.")

    elif participants <= 500:

        st.write("👥 Medium-scale events are suitable.")

    else:

        st.write("👥 Large-scale events are suitable.")

    # ---------------- PDF REPORT ----------------

    st.header("7. 📄 Download Fest Report")

    pdf_buffer = BytesIO()

    pdf = canvas.Canvas(
        pdf_buffer,
        pagesize=A4
    )

    pdf.setFont("Helvetica-Bold", 18)

    pdf.drawString(
        50, 800,
        "College Fest Planning Report"
    )

    pdf.setFont("Helvetica", 12)

    pdf.drawString(
        50, 760,
        f"Fest Name: {fest_name}"
    )

    pdf.drawString(
        50, 735,
        f"Total Budget: Rs. {budget}"
    )

    pdf.drawString(
        50, 710,
        f"Duration: {days} Days"
    )

    pdf.drawString(
        50, 685,
        f"Participants: {participants}"
    )

    y = 640

    pdf.setFont("Helvetica-Bold", 14)

    pdf.drawString(
        50, y,
        "Selected Clubs:"
    )

    y -= 30

    pdf.setFont("Helvetica", 11)

    for club in clubs:

        pdf.drawString(
            60, y,
            club
        )

        y -= 20

    y -= 20

    pdf.setFont("Helvetica-Bold", 14)

    pdf.drawString(
        50, y,
        "Budget Allocation:"
    )

    y -= 30

    pdf.setFont("Helvetica", 11)

    for _, row in budget_data.iterrows():

        pdf.drawString(
            60, y,
            f"{row['Category']}: Rs. {row['Amount']:.0f}"
        )

        y -= 20

    y -= 20

    pdf.drawString(
        50, y,
        f"Total Allocated: Rs. {allocated}"
    )

    y -= 25

    pdf.drawString(
        50, y,
        f"Remaining Budget: Rs. {remaining}"
    )

    pdf.save()

    pdf_buffer.seek(0)

    st.download_button(
        label="📥 Download Fest Report PDF",
        data=pdf_buffer,
        file_name="College_Fest_Report.pdf",
        mime="application/pdf"
    )

# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "🎉 AI Event Planner | College Fest Management System"
)
