from collections import deque

queue = deque()
token_number = 1

def generate_token():
    global token_number

    queue.append(token_number)
    print("Your token is:", token_number)

    token_number += 1


def call_next_token():
    if queue:
        print("Now serving token:", queue.popleft())
    else:
        print("No pending tokens")


def display_tokens():
    if queue:
        print("Pending tokens:", list(queue))
    else:
        print("Queue is empty")


while True:
    print("\n--- TOKEN MANAGEMENT ---")
    print("1. Generate Token")
    print("2. Call Next Token")
    print("3. Display Tokens")
    print("4. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        generate_token()

    elif choice == 2:
        call_next_token()

    elif choice == 3:
        display_tokens()

    elif choice == 4:
        break

    else:
        print("Invalid choice")
