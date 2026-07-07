# Distributed Key-Value Store using Raft Consensus

## Introduction

This project is a simple simulation of the Raft Consensus Algorithm using Python. I created this project to understand how distributed systems elect a leader, replicate data between nodes, and maintain consistent data.

The project consists of three simulated nodes. During leader election, one node becomes the leader while the remaining nodes act as followers. The leader processes client requests, replicates log entries to the follower nodes, and commits the data after receiving acknowledgements from the majority of nodes.

## Features

- Leader election using randomized timeouts
- Follower, Candidate, and Leader node states
- Majority voting
- Log replication
- Commit after majority acknowledgement
- Simple key-value store
- Leader crash simulation
- Network partition simulation
- Interactive client commands

## Project Files

- `main.py` – Starts the simulation
- `client.py` – Handles client commands
- `raft.py` – Implements leader election and log replication
- `node.py` – Defines node behavior
- `storage.py` – Implements the key-value store
- `network.py` – Placeholder for future network communication

## Commands

- `SET <key> <value>` – Store a key-value pair
- `GET <key>` – Retrieve the value of a key
- `DELETE <key>` – Remove a key from the store
- `SHOW` – Display the current cluster status
- `CRASH` – Simulate a leader failure
- `EXIT` – Exit the application

## How to Run

Run the following command from the project directory:

```bash
python main.py
```

After the program starts, enter the supported commands in the terminal to interact with the distributed key-value store.

## Conclusion

This project helped me understand the basic concepts of the Raft consensus algorithm, including leader election, log replication, majority voting, and maintaining consistent data across multiple nodes.