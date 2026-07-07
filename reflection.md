# Personal Reflection

This project helped me understand the basic concepts of the Raft consensus algorithm.

When I started this project, I found it difficult to understand how a node changes between the Follower, Candidate, and Leader states. I implemented the project step by step instead of trying to build everything at once. After completing each feature, I tested it before moving to the next one.

The most challenging part was implementing leader failure and making sure a new leader was elected correctly. I also spent time testing log replication and verifying that data was committed only after receiving acknowledgements from the majority of nodes.

By completing this project, I gained a better understanding of leader election, log replication, majority voting, and how distributed systems maintain consistent data across multiple nodes.