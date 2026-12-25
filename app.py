import streamlit as st
import pandas as pd
from google import genai
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from io import BytesIO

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
    "generate AI event suggestions and manage budget."
)

# ---------------- CLUB EVENTS ----------------

event_suggestions = {
    "Technical Club": [
        "Hackathon",
        "Coding Competition",
        "Tech Quiz",
        "Paper Presentation",
        "Project Expo"
    ],

    "Cultural Club": [
        "Dance Competition",
        "Singing Competition",
        "Drama",
        "Fashion Show",
        "Talent Show"
    ],

    "Sports Club": [
        "Volleyball",
        "Cricket",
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

    "Literary Club": [
        "Debate",
        "Essay Writing",
        "Elocution",
        "Creative Writing"
    ],

    "Photography Club": [
        "Photography Contest",
        "Photo Exhibition",
        "Reel Making",
        "Short Film Contest"
    ],

    "Music Club": [
        "Solo Singing",
        "Group Singing",
        "Instrumental Performance",
        "Music Competition"
    ]
}

# ---------------- EVENT FORM ----------------

st.header("1. Fest Details")

with st.form("event_form"):

    fest_name = st.text_input(
        "Fest Name",
        placeholder="Enter your college fest name"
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

    st.subheader("2. Select Clubs")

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
            st.session_state["submitted"] = True

            st.session_state["fest_name"] = fest_name
            st.session_state["budget"] = budget
            st.session_state["days"] = days
            st.session_state["participants"] = participants
            st.session_state["clubs"] = clubs


# ---------------- DISPLAY EVENT DETAILS ----------------

if st.session_state.get("submitted", False):

    fest_name = st.session_state["fest_name"]
    budget = st.session_state["budget"]
    days = st.session_state["days"]
    participants = st.session_state["participants"]
    clubs = st.session_state["clubs"]

    st.success("Event Details Submitted Successfully!")

    st.header("3. Event Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Budget", f"₹{budget:,}")
    col2.metric("Fest Duration", f"{days} Days")
    col3.metric("Participants", participants)

    st.write("**Fest Name:**", fest_name)

    st.write("**Selected Clubs:**")

    for club in clubs:
        st.write("✅", club)

    # ---------------- AI EVENT SUGGESTIONS ----------------

    st.header("4. AI Event Suggestions")

    if st.button("Generate AI Event Suggestions"):

        api_key = st.secrets.get("GEMINI_API_KEY", "")

        if api_key:

            try:

                client = genai.Client(
                    api_key=api_key
                )

                prompt = f"""
                Create a detailed college fest event plan.

                Fest Name: {fest_name}
                Total Budget: Rs.{budget}
                Number of Days: {days}
                Participants: {participants}

                Selected Clubs: {clubs}

                Suggest suitable events for each club.

                Include:
                1. Event names
                2. Short event descriptions
                3. Estimated event costs
                4. Required volunteers
                5. Event organization tips

                Keep the suggestions realistic and
                within the given total budget.
                """

                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt
                )

                st.success("AI Suggestions Generated Successfully!")

                st.markdown(response.text)

            except Exception as e:

                st.error("AI Service Error")

                st.write("Error Details:", str(e))

                st.info(
                    "Showing default event suggestions instead."
                )

                for club in clubs:
                    st.subheader(club)

                    for event in event_suggestions[club]:
                        st.write("•", event)

        else:

            st.warning(
                "AI API key is not configured. "
                "Showing default suggestions."
            )

            for club in clubs:

                st.subheader(club)

                for event in event_suggestions[club]:
                    st.write("•", event)

    # ---------------- SELECTED CLUB EVENTS ----------------

    st.header("5. Selected Club Events")

    for club in clubs:

        with st.expander(club):

            for event in event_suggestions[club]:
                st.write("🎯", event)

    # ---------------- BUDGET PLANNER ----------------

    st.header("6. Budget Planner")

    st.write(
        "Your total fest budget is distributed "
        "among the following categories."
    )

    budget_data = {
        "Category": [
            "Decoration",
            "Food",
            "Prizes",
            "Marketing",
            "Management"
        ],

        "Percentage": [
            20, 30, 20, 10, 20
        ]
    }

    df = pd.DataFrame(budget_data)

    df["Amount"] = (
        df["Percentage"] / 100 * budget
    ).astype(int)

    st.subheader("Budget Allocation")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Budget Visualization")

    st.bar_chart(
        df,
        x="Category",
        y="Amount",
        horizontal=True
    )

    st.subheader("Budget Summary")

    allocated = df["Amount"].sum()

    remaining = budget - allocated

    col1, col2 = st.columns(2)

    col1.metric(
        "Allocated Budget",
        f"₹{allocated:,}"
    )

    col2.metric(
        "Remaining Budget",
        f"₹{remaining:,}"
    )

    if remaining == 0:
        st.success("Your budget is fully allocated!")

    # ---------------- DOWNLOAD PDF ----------------

    st.header("7. Download Fest Report")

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

    for _, row in df.iterrows():

        pdf.drawString(
            60,
            y,
            f"{row['Category']}: Rs. {row['Amount']}"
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
        label="Download Fest Report PDF",
        data=pdf_buffer,
        file_name="College_Fest_Report.pdf",
        mime="application/pdf"
    )

# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "🎉 AI Event Planner | College Fest Management System"
)
