# Distributed Key-Value Store using Raft Consensus

## Introduction

This project is a simple simulation of the Raft Consensus Algorithm using Python. I created this project to understand how distributed systems elect a leader, replicate data between nodes, and maintain consistency.

The project contains three simulated nodes. One node becomes the leader after an election. The leader accepts client requests and replicates them to the follower nodes. Once the majority of nodes acknowledge the request, the data is committed.

## Features

- Leader election using randomized timeout
- Follower, Candidate and Leader states
- Majority voting
- Log replication
- Commit after majority acknowledgement
- Simple key-value store
- Leader crash simulation
- Network partition simulation
- Interactive client commands

## Files

- main.py - Starts the simulation
- raft.py - Controls leader election and log replication
- node.py - Defines node behavior
- storage.py - Stores key-value data
- client.py - Handles user commands

## Commands

SET <key> <value>

GET <key>

DELETE <key>

SHOW

CRASH

EXIT

## How to Run

Run the following command:

python main.py

Then enter commands from the terminal.

## Conclusion

This project helped me understand the basic working of the Raft consensus algorithm and how distributed systems maintain consistent data across multiple nodes.