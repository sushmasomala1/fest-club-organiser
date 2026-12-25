
import streamlit as st
import pandas as pd
from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from google import genai

# Page Configuration
st.set_page_config(
    page_title="AI Event Planner",
    page_icon="🎉",
    layout="wide"
)

# Title
st.title("🎉 AI Event Planner")
st.subheader("College Fest Planning System")

st.write(
    "Plan your college fest easily with AI-powered event suggestions!"
)

# Club Event Suggestions (Fallback)
event_suggestions = {
    "Sports Club": [
        "Cricket Tournament",
        "Football Match",
        "Volleyball"
    ],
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
    "Arts Club": [
        "Painting Competition",
        "Drawing Competition",
        "Poster Making"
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
    ]
}

# Event Form
st.subheader("📝 Enter Event Details")

with st.form("event_form"):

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


# Process Submitted Details
if submit:

    if fest_name.strip() and clubs:

        st.success("Event Details Submitted Successfully!")

        # Dashboard
        st.title("🎉 AI Event Planner Dashboard")

        st.subheader("📊 Event Overview")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "💰 Total Budget",
                f"₹{budget:,.0f}"
            )

        with col2:
            st.metric(
                "📅 Duration",
                f"{days} Days"
            )

        with col3:
            st.metric(
                "👥 Participants",
                f"{participants:,}"
            )

        st.info(f"Fest Name: {fest_name}")

        # Gemini AI Suggestions
        st.subheader("🤖 Gemini AI Event Suggestions")

        try:

            api_key = st.secrets["GEMINI_API_KEY"]

            client = genai.Client(api_key=api_key)

            prompt = f"""
            You are an expert college fest event planner.

            Fest Name: {fest_name}
            Total Budget: Rs. {budget}
            Duration: {days} days
            Expected Participants: {participants}
            Selected Clubs: {clubs}

            Generate 3 creative and practical event suggestions
            for each selected club.

            For every event provide:
            1. Event name
            2. Short description
            3. Estimated cost

            Keep the total estimated costs within the
            available budget.

            Format the answer clearly with club headings.
            """

            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )

            if response.text:
                st.write(response.text)
            else:
                st.warning("AI did not return any suggestions.")

        except Exception:
            st.error(
                "Gemini AI connection failed. "
                "Please check your API key and model availability."
            )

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
            budget_data.set_index("Category"),
            horizontal=True
        )

        st.dataframe(
            budget_data,
            use_container_width=True,
            hide_index=True
        )

        # PDF Report
        st.subheader("📄 Download Event Report")

        pdf_buffer = BytesIO()

        pdf = canvas.Canvas(
            pdf_buffer,
            pagesize=A4
        )

        pdf.setTitle("AI Event Planner Report")

        pdf.setFont("Helvetica-Bold", 18)

        pdf.drawString(
            50, 800,
            "AI EVENT PLANNER REPORT"
        )

        pdf.setFont("Helvetica", 12)

        y = 755

        details = [
            f"Fest Name: {fest_name}",
            f"Total Budget: Rs. {budget:,.0f}",
            f"Duration: {days} Days",
            f"Participants: {participants}",
            "",
            "Selected Clubs:"
        ]

        for item in details:

            pdf.drawString(50, y, item)
            y -= 25

        for club in clubs:

            pdf.drawString(70, y, club)
            y -= 22

        y -= 10

        pdf.drawString(50, y, "Budget Breakdown:")
        y -= 25

        for _, row in budget_data.iterrows():

            pdf.drawString(
                70,
                y,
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
