# Test Results

I tested the project using different scenarios to verify the Raft workflow.

## Test 1

Action:

Started the cluster.

Result:

One node became the leader after receiving votes from the majority.

Status:

PASS

---

## Test 2

Action:

Executed:

SET name Sakthi

Result:

The leader replicated the log to follower nodes.

The entry was committed after majority acknowledgement.

Status:

PASS

---

## Test 3

Action:

Executed:

GET name

Result:

The value "Sakthi" was returned correctly.

Status:

PASS

---

## Test 4

Action:

Crashed the leader.

Result:

The remaining nodes elected a new leader successfully.

Status:

PASS

---

## Test 5

Action:

Disconnected a node from the cluster.

Result:

The remaining nodes continued working and the disconnected node was able to reconnect later.

Status:

PASS