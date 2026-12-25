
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

    st.subheader("🎯 Select Clubs")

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

    submit = st.form_submit_button("Generate Fest Plan")


event_suggestions = {
    "Technical Club": [
        "Coding Competition",
        "Hackathon",
        "Quiz Competition",
        "Project Expo"
    ],
    "Cultural Club": [
        "Dance Competition",
        "Drama",
        "Fashion Show"
    ],
    "Sports Club": [
        "Cricket Tournament",
        "Volleyball",
        "Badminton"
    ],
    "Music Club": [
        "Singing Competition",
        "Musical Night"
    ],
    "Photography Club": [
        "Photography Contest",
        "Reel Making",
        "Photo Exhibition"
    ]
}

if submit:

    st.success("Fest Details Submitted Successfully!")

    st.write("Fest Name:", fest_name)
    st.write("Budget: ₹", budget)
    st.write("Days:", days)
    st.write("Participants:", participants)

    st.subheader("🤖 AI Event Suggestions")

    for club in clubs:
        st.write("###", club)

        for event in event_suggestions[club]:
            st.write("🎉", event)



    st.subheader("🎯 Select Clubs")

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
    st.write("Budget: ₹", budget)
    st.write("Number of Days:", days)
    st.write("Participants:", participants)

    st.subheader("🎯 Selected Clubs")

    if clubs:
        for club in clubs:
            st.write("✅", club)
    else:
        st.warning("Please select at least one club.")



    submitted = st.form_submit_button("Submit Event Details")

if submitted:
    if fest_name.strip():

        st.success("Event Details Submitted Successfully!")

        st.write("Fest Name:", fest_name)
        st.write("Budget: ₹", budget)
        st.write("Duration:", days, "Days")
        st.write("Participants:", participants)

    else:
        st.warning("Please enter Fest Name.")
