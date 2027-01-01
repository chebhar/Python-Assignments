
# Step 1: Import required libraries
from dotenv import load_dotenv
from crewai import Agent, Task, Crew

# Step 2: Load environment variables from .env
load_dotenv()

# Step 3: Get city from the user
city = input("Which city would you like to explore? ")

# Step 4: Create a Travel Planner Agent
planner = Agent(
    role="Travel Advisor",

    goal="Help users discover the three best places to visit in their chosen city.",

    backstory=(
        "You are an experienced world traveler with extensive knowledge "
        "of popular tourist destinations, local attractions, culture, "
        "and travel experiences. You provide practical and interesting "
        "recommendations to travelers."
    ),

    llm="gpt-4o-mini",

    verbose=True
)

# Step 5: Create a Task
guide = Task(
    description=(
        "Suggest exactly 3 best places to visit in {city}. "
        "Explain why each place is worth visiting."
    ),

    expected_output=(
        "A numbered list containing exactly 3 places to visit "
        "in the given city. For each place, provide its name "
        "and a brief explanation of why it is worth visiting."
    ),

    agent=planner
)

# Step 6: Create a Crew
crew = Crew(
    agents=[planner],
    tasks=[guide],
    verbose=True
)

# Step 7: Execute the Crew
result = crew.kickoff(inputs={"city": city})

# Step 8: Display the result
print("\n========== TRAVEL RECOMMENDATIONS ==========")
print(result)
