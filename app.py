
import streamlit as st
import pandas as pd
from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from google import genai


st.set_page_config(
    page_title="AI Event Planner",
    page_icon="🎉",
    layout="wide"
)

st.title("🎉 AI Event Planner")
st.subheader("College Fest Planning System")

st.write("Plan your college fest easily with AI-powered event suggestions!")

# Club event suggestions
event_suggestions = {
    "Technical Club": [
        "Hackathon",
        "Coding Competition",
        "Tech Quiz"
    ],
    "Cultural Club": [
        "Dance Competition",
        "Singing Competition",
        "Drama"
    ],
    "Sports Club": [
        "Cricket Tournament",
        "Football Match",
        "Volleyball"
    ],
    "Literary Club": [
        "Debate Competition",
        "Essay Writing",
        "Poetry Competition"
    ],
    "Photography Club": [
        "Photography Contest",
        "Reel Making",
        "Photo Exhibition"
    ],
    "Arts Club": [
        "Painting Competition",
        "Drawing Competition",
        "Poster Making"
    ]
}

# Event Form
with st.form("event_form"):

    st.subheader("📝 Enter Event Details")

    fest_name = st.text_input("Fest Name")

    budget = st.number_input(
        "Budget (₹)",
        min_value=1000,
        value=50000
    )

    days = st.number_input(
        "Number of Days",
        min_value=1,
        value=2
    )

    participants = st.number_input(
        "Expected Participants",
        min_value=1,
        value=100
    )

    clubs = st.multiselect(
        "Select Clubs",
        list(event_suggestions.keys())
    )

    submit = st.form_submit_button(
        "Submit Event Details"
    )


# Dashboard
if submit:

    if fest_name.strip() and clubs:

        st.success("Event Details Submitted Successfully!")

        st.title("🎉 AI Event Planner Dashboard")

        st.subheader("📊 Event Overview")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "💰 Total Budget",
                f"₹{budget:,}"
            )

        with col2:
            st.metric(
                "📅 Duration",
                f"{days} Days"
            )

        with col3:
            st.metric(
                "👥 Participants",
                participants
            )

        st.info(f"Fest Name: {fest_name}")

       # Gemini AI Event Suggestions

st.subheader("🤖 Gemini AI Event Suggestions")

try:
    client = genai.Client(
        api_key=st.secrets["GEMINI_API_KEY"]
    )

    prompt = f"""
    You are a college fest event planner.

    Fest Name: {fest_name}
    Budget: Rs. {budget}
    Duration: {days} days
    Participants: {participants}
    Selected Clubs: {clubs}

    Suggest 3 creative events for each club.
    Include a short description and estimated cost.
    Keep suggestions within the available budget.
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    st.write(response.text)

except Exception as e:
    st.error("Gemini AI Error. Please check API settings.")

        # Selected Clubs
        st.subheader("🎯 Selected Clubs")

        for club in clubs:
            st.write("✅", club)

        # Budget Breakdown
        st.subheader("💰 Budget Breakdown")

        allocations = {
            "Stage & Decoration": 25,
            "Food & Refreshments": 30,
            "Events & Prizes": 20,
            "Marketing": 10,
            "Other Expenses": 15
        }

        budget_data = pd.DataFrame({
            "Category": list(allocations.keys()),
            "Amount": [
                budget * percentage / 100
                for percentage in allocations.values()
            ]
        })

        st.bar_chart(
            budget_data.set_index("Category")
        )

        st.dataframe(
            budget_data,
            use_container_width=True
        )

        # PDF Report
        st.subheader("📄 Download Event Report")

        pdf_buffer = BytesIO()

        pdf = canvas.Canvas(
            pdf_buffer,
            pagesize=A4
        )

        pdf.setFont("Helvetica-Bold", 18)

        pdf.drawString(
            50, 800,
            "AI EVENT PLANNER REPORT"
        )

        pdf.setFont("Helvetica", 12)

        y = 750

        details = [
            f"Fest Name: {fest_name}",
            f"Total Budget: Rs. {budget}",
            f"Duration: {days} Days",
            f"Participants: {participants}",
            "",
            "Selected Clubs:"
        ]

        for item in details:

            pdf.drawString(50, y, item)
            y -= 25

        for club in clubs:

            pdf.drawString(
                70, y,
                club
            )

            y -= 25

            for event in event_suggestions[club]:

                pdf.drawString(
                    90, y,
                    "- " + event
                )

                y -= 20

        y -= 10

        pdf.drawString(
            50, y,
            "Budget Breakdown:"
        )

        y -= 25

        for index, row in budget_data.iterrows():

            pdf.drawString(
                70, y,
                f"{row['Category']}: Rs. {row['Amount']:,.2f}"
            )

            y -= 20

        pdf.save()

        pdf_buffer.seek(0)

        st.download_button(
            label="📄 Download Event Report PDF",
            data=pdf_buffer,
            file_name="Event_Report.pdf",
            mime="application/pdf"
        )

    else:

        st.warning(
            "Please enter Fest Name and select at least one Club."
        )
