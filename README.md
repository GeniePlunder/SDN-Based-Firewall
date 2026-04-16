# SDN-Based Firewall Simulation - Orange Problem

## 1. Problem Statement & Objective
The goal of this project is to implement an SDN-based firewall using Mininet and the POX controller. The firewall is designed to:
* Handle `packet_in` events from the switch to the controller.
* Implement match-action flow rules using OpenFlow.
* Block unauthorized traffic (h1 to h3) while allowing legitimate traffic (h1 to h2).
* Maintain real-time logs of all blocked communication attempts.

---

## 2. System Setup & Topology
* **Controller:** POX (running `forwarding.l2_learning` and custom `sdn_firewall` logic).
* **Network Emulator:** Mininet.
* **Topology:** 1 Open vSwitch (s1) connected to 3 Hosts (h1, h2, h3).
* **Operating System:** Ubuntu 20.04/22.04 VM].

### Execution Commands:
1. **Start POX:** `./pox.py forwarding.l2_learning sdn_firewall`
2. **Start Mininet:** `sudo mn --topo single,3 --controller remote,ip=127.0.0.1,port=6633`
3. **Open Wireshark:** `sudo wireshark &`

---

## 3. Implementation Logic
The controller logic follows the **Match-Action** design:
1. **Match:** Identifies IPv4 packets where Source IP is `10.0.0.1` and Destination IP is `10.0.0.3`.
2. **Action:** The controller sends an `ofp_flow_mod` message with an empty action list, which instructs the switch to **DROP** the packets.
3. **Logging:** Every blocked packet triggers a `log.info` entry in the controller console.

---

## 4. Performance Observation & Validation

### A. Functional Correctness (Ping Tests)
We demonstrate allowed vs. blocked traffic.
* **h1 -> h2:** Successful connectivity (Allowed).
* **h1 -> h3:** 100% packet loss (Blocked by Firewall).

![Ping Results](screenshots/Mininet_demo.jpeg)

### B. Controller Logs & Monitoring
Real-time logging of blocked packets as per the "Orange Problem" requirements.

![Controller Logs](screenshots/Blocking_log.jpeg)

### C. Switch Flow Table
Verification that the firewall rule is physically installed in the switch.
`Command: sh ovs-ofctl dump-flows s1`

![Flow Table](screenshots/Mininet_verification.jpeg)

### D. Throughput Analysis (iperf)
Measurement of bandwidth for allowed traffic flows.

![iperf Results](screenshots/iperf.jpeg)
![iperf Results](screenshots/iperf2.jpeg)

### E. Wireshark Packet Analysis
Evidence of the `OFPT_FLOW_MOD` message confirming Controller-Switch interaction.

![Wireshark Capture](screenshots/Wireshark.jpeg)

---

## 5. References
* [1] POX Controller Documentation (noxrepo).
