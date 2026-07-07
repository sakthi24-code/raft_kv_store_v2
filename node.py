from storage import KeyValueStore


class Node:
    def __init__(self, node_id):
        self.node_id = node_id

        # Raft state
        self.state = "Follower"
        self.current_term = 0
        self.voted_for = None

        # Log replication
        self.log = []
        self.commit_index = -1

        # Key-value database
        self.store = KeyValueStore()

        # Node status
        self.alive = True

    def crash(self):
        self.alive = False
        self.state = "Crashed"
        print(f"Node {self.node_id} has crashed.")

    def recover(self):
        self.alive = True
        self.become_follower()
        print(f"Node {self.node_id} recovered and became Follower.")

    def become_follower(self):
        self.state = "Follower"
        self.voted_for = None

    def become_candidate(self):
        self.state = "Candidate"
        self.current_term += 1
        self.voted_for = self.node_id

    def become_leader(self):
        self.state = "Leader"

    def add_log_entry(self, command):
        self.log.append(command)

    def commit_entries(self):
        while self.commit_index + 1 < len(self.log):
            self.commit_index += 1

            operation = self.log[self.commit_index]

            if operation[0] == "SET":
                self.store.set(operation[1], operation[2])

            elif operation[0] == "DELETE":
                self.store.delete(operation[1])

    def show_status(self):
        print(f"\n===== Node {self.node_id} =====")
        print(f"State        : {self.state}")
        print(f"Current Term : {self.current_term}")
        print(f"Voted For    : {self.voted_for}")
        print(f"Commit Index : {self.commit_index}")
        print(f"Log Entries  : {self.log}")
        print(f"Data         : {self.store.show_all()}")