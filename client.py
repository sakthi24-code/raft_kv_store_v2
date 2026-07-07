class Client:
    def __init__(self, cluster):
        self.cluster = cluster

    def execute(self, command):
        parts = command.strip().split()

        if len(parts) == 0:
            return

        action = parts[0].upper()

        # ---------------- SET ----------------
        if action == "SET" and len(parts) == 3:
            key = parts[1]
            value = parts[2]

            self.cluster.replicate_log("SET", key, value)

        # ---------------- GET ----------------
        elif action == "GET" and len(parts) == 2:
            key = parts[1]

            if self.cluster.leader is None:
                print("No leader available.")
                return

            print(self.cluster.leader.store.get(key))

        # ---------------- DELETE ----------------
        elif action == "DELETE" and len(parts) == 2:
            key = parts[1]

            # Delete through Raft log replication
            self.cluster.replicate_log("DELETE", key, "")

        # ---------------- SHOW ----------------
        elif action == "SHOW":
            self.cluster.show_cluster()

        # ---------------- CRASH ----------------
        elif action == "CRASH":
            self.cluster.crash_leader()

        else:
            print("Invalid command.")