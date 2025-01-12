import random
import json
import time

# Load keyword-response pairs from a JSON file
def load_responses(responses):
    with open(responses, "r") as file:
        return json.load(file)

# Save chat log to a file
def save_chat_log(log, responses="chat_log.txt"):
    with open(responses, "w") as file:
        for entry in log:
            file.write(f"{entry}\n")

# Simulate typing delay
def typing_delay():
    time.sleep(random.uniform(0.5, 1.5))

# Main chat function
def chat():
    # Load responses
    responses = load_responses("responses.json")
    keywords = responses["keywords"]
    random_responses = responses["random_responses"]

    # Generate agent name
    agent_names = ["Alex", "Jordan", "Taylor", "Morgan", "Sam"]
    agent_name = random.choice(agent_names)

    # Start chat
    print("Welcome to the University of Poppleton Chat!")
    user_name = input("What's your name? ").strip()
    print(f"Hello, {user_name}! My name is {agent_name}, and I'm here to help you.")

    chat_log = []
    chat_log.append(f"User: {user_name}")
    chat_log.append(f"Agent: {agent_name}")

    while True:
        user_input = input(f"{user_name}: ").strip().lower()
        chat_log.append(f"{user_name}: {user_input}")

        if user_input in ["bye", "quit", "exit"]:
            print(f"{agent_name}: Goodbye, {user_name}! Have a great day!")
            chat_log.append(f"{agent_name}: Goodbye, {user_name}! Have a great day!")
            break

        # Randomly disconnect
        if random.random() < 0.05:  # 5% chance
            print(f"{agent_name}: Oops! It seems I've been disconnected. Please try again later.")
            chat_log.append(f"{agent_name}: Oops! It seems I've been disconnected. Please try again later.")
            break

        # Check for keywords
        response = None
        for keyword, reply in keywords.items():
            if keyword in user_input:
                response = random.choice(reply)
                break

        # Default response
        if not response:
            response = random.choice(random_responses)

        # Personalize response
        response = response.replace("{user}", user_name)
        typing_delay()
        print(f"{agent_name}: {response}")
        chat_log.append(f"{agent_name}: {response}")

    # Save chat log
    save_chat_log(chat_log)

# Run the chat
if __name__ == "__main__":
    chat()
