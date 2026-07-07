# Design Document

## Project Design

This project contains three nodes that work together as a small Raft cluster.

Each node stores:

- Current term
- Current state
- Vote information
- Log entries
- Commit index
- Local key-value data

## Leader Election

Each node receives a random timeout.

The node with the smallest timeout becomes a candidate and requests votes from the other nodes.

If it receives votes from the majority, it becomes the leader.

## Log Replication

The leader accepts client commands.

The command is copied to all follower nodes.

After the majority acknowledge the command, it is committed to every node.

## Key-Value Store

Every node stores data using a simple dictionary.

Supported operations:

- SET
- GET
- DELETE

## Failure Handling

The project can simulate:

- Leader crash
- New leader election
- Network partition
- Node recovery

## Limitations

This is a learning project. It simulates the basic concepts of the Raft algorithm and does not implement every feature of the original Raft protocol.