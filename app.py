
import streamlit as st

st.set_page_config(
    page_title="AI Event Planner",
    page_icon="🎉",
    layout="wide"
)

st.title("🎉 AI Event Planner")
st.subheader("College Fest Planning System")

st.write("Enter your event details below.")

event_suggestions = {
    "Technical Club": [
        "Hackathon",
        "Coding Competition",
        "AI Project Expo"
    ],
    "Cultural Club": [
        "Dance Competition",
        "Drama",
        "Fashion Show"
    ],
    "Sports Club": [
        "Cricket",
        "Volleyball",
        "Badminton"
    ],
    "Music Club": [
        "Singing Competition",
        "Musical Night"
    ],
    "Photography Club": [
        "Photography Contest",
        "Reel Making"
    ]
}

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

    st.subheader("🎯 Select Clubs")

    clubs = st.multiselect(
        "Choose participating clubs",
        list(event_suggestions.keys())
    )

    submit = st.form_submit_button("Submit Event Details")

submit = st.form_submit_button("Submit Event Details")


if submit:
    if fest_name.strip() and clubs:

        st.success("Event Details Submitted Successfully!")

        st.title("🎉 AI Event Planner Dashboard")
        st.subheader("📊 Event Overview")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("💰 Total Budget", f"₹{budget:,}")

        with col2:
            st.metric("📅 Duration", f"{days} Days")

        with col3:
            st.metric("👥 Participants", participants)

        st.info(f"Fest Name: {fest_name}")

        st.subheader("🤖 AI Event Suggestions")

        for club in clubs:
            st.write("###", club)

            for event in event_suggestions[club]:
                st.write("🎉", event)

        st.subheader("🎯 Selected Clubs")




        for club in clubs:
            st.write("✅", club)

        st.header("💰 Budget Planner")

        decoration = budget * 0.20
        food = budget * 0.30
        prizes = budget * 0.20
        marketing = budget * 0.10
        management = budget * 0.20

        st.write("Decoration Budget: ₹", decoration)
        st.write("Food Budget: ₹", food)
        st.write("Prizes Budget: ₹", prizes)
        st.write("Marketing Budget: ₹", marketing)
        st.write("Management Budget: ₹", management)

        st.success(
            "Total Budget Allocated: ₹" + str(budget)
        )

        
        st.subheader("📊 Budget Visualization")

        import pandas as pd

        budget_data = pd.DataFrame({
            "Category": [
                "Decoration",
                "Food",
                "Prizes",
                "Marketing",
                "Management"
            ],
            "Allocated Budget (₹)": [
                decoration,
                food,
                prizes,
                marketing,
                management
            ]
        })

        st.bar_chart(
            budget_data,
            x="Category",
            y="Allocated Budget (₹)",
            color="#4CAF50"
        )

        st.write("### 💰 Budget Breakdown")

        st.write(f"🎨 Decoration: ₹{decoration:,.0f}")
        st.write(f"🍽️ Food: ₹{food:,.0f}")
        st.write(f"🏆 Prizes: ₹{prizes:,.0f}")
        st.write(f"📢 Marketing: ₹{marketing:,.0f}")
        st.write(f"⚙️ Management: ₹{management:,.0f}")



        st.subheader("🤖 Smart Event Recommendations")

        st.write("Based on your budget and participants:")

        if budget <= 20000:
            st.info("Recommended: Small-scale competitions and workshops")

        elif budget <= 50000:
            st.info("Recommended: Hackathons, cultural events and sports competitions")

        else:
            st.info("Recommended: Grand events, project expos and musical nights")

        if participants <= 100:
            st.write("👥 Small group events are suitable.")

        elif participants <= 500:
            st.write("👥 Medium-scale events are suitable.")

        else:
            st.write("👥 Large-scale events are suitable.")

        st.subheader("📅 Event Schedule Generator")

        st.write("Day-wise College Fest Schedule")

        for day in range(1, int(days) + 1):

            st.write(f"### 📌 Day {day}")

            if day == 1:
                st.write("09:00 AM - Inauguration")
                st.write("10:00 AM - Coding Competition")
                st.write("12:00 PM - Lunch")
                st.write("02:00 PM - Project Expo")
                st.write("04:00 PM - Cultural Events")

            elif day == 2:
                st.write("09:00 AM - Sports Events")
                st.write("11:00 AM - Photography Contest")
                st.write("01:00 PM - Lunch")
                st.write("02:00 PM - Dance Competition")
                st.write("04:00 PM - Prize Distribution")

            else:
                st.write("09:00 AM - Club Activities")
                st.write("11:00 AM - Special Events")
                st.write("01:00 PM - Lunch")
                st.write("02:00 PM - Fun Activities")
                st.write("04:00 PM - Closing Ceremony")

        st.subheader("📊 Event Summary Dashboard")

        total_events = sum(
            len(event_suggestions[club])
            for club in clubs
        )

        col1, col2 = st.columns(2)
        col3, col4 = st.columns(2)

        col1.metric("Selected Clubs", len(clubs))
        col2.metric("Total Budget", f"₹{budget:,.0f}")
        col3.metric("Fest Duration", f"{days} Days")
        col4.metric("Participants", participants)

        st.info(f"🎉 Total Suggested Events: {total_events}")

        from reportlab.lib.pagesizes import A4
        from reportlab.pdfgen import canvas
        from io import BytesIO

        pdf_buffer = BytesIO()

        pdf = canvas.Canvas(pdf_buffer, pagesize=A4)

        pdf.setFont("Helvetica-Bold", 18)
        pdf.drawString(150, 800, "AI EVENT PLANNER REPORT")

        pdf.setFont("Helvetica", 12)

        pdf.drawString(50, 750, f"Fest Name: {fest_name}")
        pdf.drawString(50, 720, f"Budget: Rs. {budget}")
        pdf.drawString(50, 690, f"Duration: {days} Days")
        pdf.drawString(50, 660, f"Participants: {participants}")

        pdf.drawString(50, 620, "Selected Clubs:")

        y = 590

        for club in clubs:
            pdf.drawString(70, y, club)
            y -= 25

        y -= 10
        pdf.drawString(50, y, "Budget Breakdown:")

        y -= 30

        pdf.drawString(70, y, f"Decoration: Rs. {decoration}")
        y -= 25
        pdf.drawString(70, y, f"Food: Rs. {food}")
        y -= 25
        pdf.drawString(70, y, f"Prizes: Rs. {prizes}")
        y -= 25
        pdf.drawString(70, y, f"Marketing: Rs. {marketing}")
        y -= 25
        pdf.drawString(70, y, f"Management: Rs. {management}")

        pdf.save()

        pdf_buffer.seek(0)

        st.download_button(
            label="📄 Download Event Report PDF",
            data=pdf_buffer,
            file_name="Event_Report.pdf",
            mime="application/pdf"
        )








    elif not fest_name.strip():
        st.warning("Please enter Fest Name.")

    else:
        st.warning("Please select at least one club.")
        
