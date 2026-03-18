# main.py

from classifier import classify_intent
from router import route_and_respond
from logger import log_route


def main():

    print("LLM Prompt Router")
    print("Type 'exit' to stop\n")

    while True:

        user_message = input("You: ")

        if user_message.lower() == "exit":
            print("Exiting...")
            break

        # Step 1: classify intent
        intent_data = classify_intent(user_message)

        intent = intent_data["intent"]
        confidence = intent_data["confidence"]

        print(f"\nDetected Intent: {intent}")
        print(f"Confidence: {confidence}")

        # Step 2: route to expert
        final_response = route_and_respond(user_message, intent_data)

        print("\nAI Response:")
        print(final_response)

        # Step 3: log request
        log_route(intent, confidence, user_message, final_response)

        print("\n---\n")


if __name__ == "__main__":
    main()