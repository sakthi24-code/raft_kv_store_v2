from raft import RaftCluster
from client import Client

cluster = RaftCluster()
client = Client(cluster)

print("\n===== Raft Distributed Key-Value Store =====")

cluster.start_election()

while True:
    print("\nAvailable Commands:")
    print("1. SET <key> <value>")
    print("2. GET <key>")
    print("3. DELETE <key>")
    print("4. SHOW")
    print("5. CRASH")
    print("6. EXIT")

    command = input("\nEnter command: ").strip()

    if command.upper() == "EXIT":
        print("Exiting...")
        break

    elif command.upper() == "SHOW":
        cluster.show_cluster()

    elif command.upper() == "CRASH":
        cluster.crash_leader()

    else:
        client.execute(command)