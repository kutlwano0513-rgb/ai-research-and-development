def research_assistant():
    print("AI Research Assistant")
    print("---------------------")

    while True:
        question = input("\nEnter a research topic (or 'exit'): ")

        if question.lower() == "exit":
            print("Session ended.")
            break

        if not question.strip():
            print("Please enter a topic.")
            continue

        print("\nResearch topic recorded:")
        print(question)

        with open("research_notes.txt", "a") as file:
            file.write(question + "\n")

        print("Saved successfully!")


if __name__ == "__main__":
    research_assistant()
