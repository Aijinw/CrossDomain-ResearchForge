# Distributed systems — Adaptive fault detection

**Illustrative design; not an executed study.**

**Task:** Detect service failures promptly without excessive monitoring traffic or false alarms.

**Abstractions:** noisy observations, sequential diagnosis, resource allocation and fault propagation.

**External leads:** sequential testing, reliability engineering, adaptive sampling and fault isolation. Inspect assumptions about independent samples, stationarity and ground-truth labels before transfer.

**Candidate design:** combine inexpensive heartbeat or latency features with selective diagnostic probes, triggered by calibrated evidence of failure. Use hysteresis or explicit recovery conditions to reduce oscillation. Compare against known adaptive failure detectors; do not presume the design is new.

**Test:** inject crash, delay and partition scenarios under controlled loads. Measure detection delay, false alarms, probe traffic and recovery stability; include correlated delays and transient spikes. Reject if the policy cannot distinguish failures from congestion at matched monitoring overhead.
