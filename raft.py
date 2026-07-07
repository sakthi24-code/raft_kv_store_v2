import random
from node import Node


class RaftCluster:
    def __init__(self):
        self.nodes = [
            Node(1),
            Node(2),
            Node(3)
        ]
        self.leader = None

    def show_cluster(self):
        print("\n===== Cluster Status =====")
        for node in self.nodes:
            node.show_status()

    def start_election(self):
        print("\nStarting Leader Election...")

        # Get only active nodes
        alive_nodes = [node for node in self.nodes if node.alive]

        # Majority is based on the original cluster size (3 nodes)
        majority = (len(self.nodes) // 2) + 1

        # Cannot elect a leader if majority is impossible
        if len(alive_nodes) < majority:
            print("\nElection failed. Not enough active nodes to reach majority.")
            return

        timeouts = {}

        for node in alive_nodes:
            timeout = random.randint(150, 300)
            timeouts[node.node_id] = timeout
            print(f"Node {node.node_id} timeout: {timeout} ms")

        candidate = min(alive_nodes, key=lambda n: timeouts[n.node_id])

        candidate.become_candidate()

        print(f"\nNode {candidate.node_id} became Candidate.")

        votes = 1

        for node in alive_nodes:
            if node.node_id != candidate.node_id:
                node.voted_for = candidate.node_id
                votes += 1
                print(f"Node {node.node_id} voted for Node {candidate.node_id}")

        if votes >= majority:
            candidate.become_leader()
            self.leader = candidate
            print(f"\nNode {candidate.node_id} is elected as Leader with {votes} votes.")
        else:
            print("\nElection failed. Majority was not reached.")

    def replicate_log(self, operation, key, value):
        if self.leader is None:
            print("No leader available.")
            return

        if operation == "DELETE":
            print(f"\nLeader received command: DELETE {key}")
        else:
            print(f"\nLeader received command: {operation} {key} {value}")

        # Add log entry to leader
        self.leader.add_log_entry((operation, key, value))

        acknowledgements = 1

        # Replicate to active followers
        for node in self.nodes:
            if node != self.leader and node.alive:
                node.add_log_entry((operation, key, value))
                acknowledgements += 1
                print(f"Node {node.node_id} acknowledged the log entry.")

        majority = (len(self.nodes) // 2) + 1

        if acknowledgements >= majority:
            print("\nMajority acknowledged. Committing entry...")

            for node in self.nodes:
                if node.alive:
                    node.commit_entries()

            print("Entry committed successfully.")
        else:
            print("\nMajority was not reached. Entry not committed.")

    def crash_leader(self):
        if self.leader is None:
            print("\nNo leader available.")
            return

        print(f"\nLeader Node {self.leader.node_id} is crashing...")

        self.leader.crash()
        self.leader = None

        print("\nStarting new election...")
        self.start_election()

    def disconnect_node(self, node_id):
        for node in self.nodes:
            if node.node_id == node_id:
                node.alive = False
                node.state = "Disconnected"
                print(f"\nNode {node_id} has been disconnected from the network.")
                return

    def reconnect_node(self, node_id):
        for node in self.nodes:
            if node.node_id == node_id:
                node.alive = True
                node.become_follower()
                print(f"\nNode {node_id} reconnected to the network.")
                return