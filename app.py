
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


if submit:

    if fest_name.strip() and clubs:

        st.success("Event Details Submitted Successfully!")

        st.subheader("📋 Fest Details")

        st.write("Fest Name:", fest_name)
        st.write("Budget: ₹", budget)
        st.write("Duration:", days, "Days")
        st.write("Participants:", participants)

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


    elif not fest_name.strip():
        st.warning("Please enter Fest Name.")

    else:
        st.warning("Please select at least one club.")
