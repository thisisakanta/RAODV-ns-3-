# RAODV Implementation in NS-3

**Student ID**: 2005047

## What is RAODV?

RAODV (Reverse AODV) is a modified version of the AODV routing protocol for mobile wireless networks. The main difference is that RAODV uses **broadcast replies** instead of unicast replies to improve route discovery.

## What I Changed

### 1. New Packet Type

- Added `AODVTYPE_REV_RREQ = 5` for reverse route requests

### 2. Modified Functions

- `SendReply()` → Now broadcasts instead of unicast
- `SendReplyByIntermediateNode()` → Also broadcasts
- Added `RecvReverseRequest()` → Handles new packet type

### 3. Files Modified

- `manet-routing-compare.cc` → Added RAODV protocol option
- `raodv-routing-protocol.cc` → Main protocol changes
- `raodv-packet.h` → Added new packet type

## How to Run

### 1. Setup

```bash
# Copy raodv folder to NS-3 src directory
cp -r code/raodv /path/to/ns3/src/

# Build NS-3
cd /path/to/ns3
./ns3 build

# Copy simulation file
cp code/manet-routing-compare.cc /path/to/ns3/scratch/
```

### 2. Run Simulation

```bash
# Run RAODV
./ns3 run "scratch/manet-routing-compare --protocol=RAODV"

# Run AODV for comparison
./ns3 run "scratch/manet-routing-compare --protocol=AODV"
```

### 3. Parameters You Can Change

- `--nWifis=50` → Number of nodes
- `--nodeSpeed=10` → Speed of nodes (m/s)
- `--packetsPerSecond=100` → Traffic rate

## Results

### Performance Comparison (Node Speed = 10 m/s):

| Metric                | AODV       | RAODV     |
| --------------------- | ---------- | --------- |
| Throughput            | 15.08 kb/s | 9.76 kb/s |
| Packet Delivery Ratio | 19.75%     | 17.10%    |
| Packet Drop Ratio     | 74.57%     | 73.63%    |
| Average Delay         | 0.020s     | 0.165s    |

### Generate Graphs

```bash
python3 code/graph.py
```

## Files in This Project

```
code/
├── manet-routing-compare.cc    # Main simulation
├── graph.py                    # Make graphs
├── run.sh                      # Run script
└── raodv/                      # RAODV implementation
    ├── helper/                 # Helper files
    ├── model/                  # Core protocol code
    └── examples/               # Example code
```

## Key Code Changes

The main change is in `raodv-routing-protocol.cc`:

```cpp
// New packet type handling
case AODVTYPE_REV_RREQ: {
    RecvReverseRequest(packet, receiver, sender);
    break;
}

// New function at line 1320
RecvReverseRequest(Ptr<Packet> p, Ipv4Address receiver, Ipv4Address sender)
```

## What RAODV Does Differently

1. **Broadcast Replies**: Instead of sending replies directly to the source, RAODV broadcasts them
2. **Reverse Requests**: Uses a new packet type for reverse route discovery
3. **Better Route Propagation**: More nodes learn about routes

This can help in some scenarios but may increase network overhead.
