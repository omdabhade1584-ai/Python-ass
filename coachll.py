class Coach:
    """Represents a single Train Coach (Node)."""
    def __init__(self, coach_id, passengers):
        self.coach_id = coach_id      # e.g., "S1", "A1", "B2"
        self.passengers = passengers
        self.next = None              # Coupling to the next coach


class Train:
    """Represents the Train (Singly Linked List)."""
    def __init__(self):
        self.engine = None            # Head pointer (starts with just the engine)

    def attach_after_engine(self, coach_id, passengers):
        """Attach a coach right behind the engine (Insert at Beginning)."""
        new_coach = Coach(coach_id, passengers)
        new_coach.next = self.engine
        self.engine = new_coach

    def attach_at_end(self, coach_id, passengers):
        """Attach a coach at the back of the train (Insert at End)."""
        new_coach = Coach(coach_id, passengers)
        if self.engine is None:
            self.engine = new_coach
            return

        temp = self.engine
        while temp.next:
            temp = temp.next
        temp.next = new_coach

    def detach_coach(self, coach_id):
        """Detach a specific coach by ID (Delete Node)."""
        temp = self.engine
        prev = None

        # If the first coach right after the engine is to be removed
        if temp and temp.coach_id == coach_id:
            self.engine = temp.next
            print(f"Detached coach {coach_id}.")
            return

        # Search for the coach to detach
        while temp and temp.coach_id != coach_id:
            prev = temp
            temp = temp.next

        if temp is None:
            print(f"Coach {coach_id} not found on this train.")
            return

        # Unlink the coach and reconnect neighbors
        prev.next = temp.next
        print(f"Detached coach {coach_id}.")

    def display_train(self):
        """Walk through the train from engine to last coach (Traverse)."""
        formation = ["[ENGINE]"]
        temp = self.engine
        while temp:
            formation.append(f"[{temp.coach_id} ({temp.passengers} pax)]")
            temp = temp.next
        formation.append("[END]")
        print(" -> ".join(formation))


# Example Usage
if __name__ == "__main__":
    train = Train()

    # Building the train
    train.attach_at_end("S1", 72)
    train.attach_at_end("S2", 68)
    train.attach_after_engine("A1", 46)  # AC coach attached right behind engine
    train.attach_at_end("S3", 70)

    print("Initial Train Formation:")
    train.display_train()

    # Detaching a coach from the middle
    print("\nRemoving S2 for maintenance...")
    train.detach_coach("S2")
    train.display_train()
