
import streamlit as st

st.set_page_config(
    page_title="AI Event Planner",
    page_icon="🎉",
    layout="wide"
)

st.title("🎉 AI Event Planner")
st.subheader("College Fest Planning System")

st.write("Enter your event details below.")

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
        "Choose participating clubs",
        [
            "Technical Club",
            "Cultural Club",
            "Sports Club",
            "Music Club",
            "Photography Club"
        ]
    )

    submit = st.form_submit_button("Submit Event Details")

if submit:
    st.success("Event Details Submitted Successfully!")


    st.write("Fest Name:", fest_name)
    st.write("Total Budget: ₹", budget)
    st.write("Number of Days:", days)
    st.write("Expected Participants:", participants)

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

    st.success("Total Budget Allocated: ₹" + str(budget))
    
st.subheader("🎯 Select Clubs")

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

clubs = st.multiselect(
    "Choose participating clubs",
    list(event_suggestions.keys())
)

if submit:
    if fest_name.strip():

        st.success("Event Details Submitted Successfully!")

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

        if clubs:
            for club in clubs:
                st.write("✅", club)
        else:
            st.warning("Please select at least one club.")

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

        st.success("Total Budget Allocated: ₹" + str(budget))

    else:
        st.warning("Please enter Fest Name.")



    

    
