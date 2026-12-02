
# Hospital Patient Queue Management

queue = []

# Enqueue operation
def enqueue():
    token = int(input("Enter patient token: "))
    queue.append(token)
    print("Patient added successfully")

# Dequeue operation
def dequeue():
    if len(queue) == 0:
        print("Queue Underflow")
    else:
        print("Served patient:", queue.pop(0))

# Display front
def front():
    if len(queue) == 0:
        print("Queue is empty")
    else:
        print("Front patient:", queue[0])

# Display rear
def rear():
    if len(queue) == 0:
        print("Queue is empty")
    else:
        print("Rear patient:", queue[-1])

# Display queue
def display():
    if len(queue) == 0:
        print("Queue is empty")
    else:
        print("Patient Queue:", queue)

# Main program
while True:

    print("\n--- Hospital Patient Queue ---")
    print("1. Enqueue")
    print("2. Dequeue")
    print("3. Front")
    print("4. Rear")
    print("5. Display")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        enqueue()

    elif choice == 2:
        dequeue()

    elif choice == 3:
        front()

    elif choice == 4:
        rear()

    elif choice == 5:
        display()

    elif choice == 6:
        print("Thank you!")
        break

    else:
        print("Invalid choice")
