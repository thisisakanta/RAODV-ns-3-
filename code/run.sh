# #!/bin/bash 
 
# OUTPUT_DIR="sim_results" 
# mkdir -p $OUTPUT_DIR 
 
# # Parameters 
# NODES=(20 40 70 100) 
# PACKETS=(100 200 300 400) 
# SPEEDS=(5 10 15 20) 
 
# for n in "${NODES[@]}"; do 
#   for p in "${PACKETS[@]}"; do 
#     for s in "${SPEEDS[@]}"; do 
#       ./ns3 run "scratch/manet-routing-compare.cc --protocol=RAODV --nNodes=$n --nodeSpeed=$s --packetsPerSecond=$p --CSVfileName=aodvcsv-$n-$s-$p.csv --flowMonitor=true --traceMobility=true --trFileName=aodv-$n-$s-$p" &> aodv-$n-$s-$p.data 
#     done 
#   done 
# done



#!/bin/bash

# Fixed Parameters
NODES=50
PACKET_RATE=100
NODE_SPEED=20

# CSV file names
CSV_FILE_NODE_SPEED="cc_aodv_simulation_node_speed.csv"
CSV_FILE_NODE_COUNT="cc_aodv_simulation_node_count.csv"
CSV_FILE_PACKET_RATE="cc_aodv_simulation_packet_rate.csv"

# Clear previous CSV files if they exist
# rm -f $CSV_FILE_NODE_SPEED $CSV_FILE_NODE_COUNT $CSV_FILE_PACKET_RATE

# 1. For fixed nNodes=50 and packetsPerSecond=4, vary nodeSpeed (5, 10, 15, 20)

echo "Running simulation for fixed nNodes=50, packetsPerSecond=4, varying nodeSpeed..."

./ns3 run "scratch/manet-routing-compare  --protocol=RAODV --nNodes=$NODES   --packetsPerSecond=$PACKET_RATE --nodeSpeed=5m/s --CSVfileName=$CSV_FILE_NODE_SPEED"
./ns3 run "scratch/manet-routing-compare --protocol=RAODV --nNodes=$NODES --packetsPerSecond=$PACKET_RATE --nodeSpeed=10m/s --CSVfileName=$CSV_FILE_NODE_SPEED"
./ns3 run "scratch/manet-routing-compare --protocol=RAODV --nNodes=$NODES --packetsPerSecond=$PACKET_RATE --nodeSpeed=15m/s --CSVfileName=$CSV_FILE_NODE_SPEED"
./ns3 run "scratch/manet-routing-compare --protocol=RAODV --nNodes=$NODES --packetsPerSecond=$PACKET_RATE --nodeSpeed=20m/s --CSVfileName=$CSV_FILE_NODE_SPEED"

# # 2. For fixed packetsPerSecond=4 and nodeSpeed=20, vary nNodes (20, 40, 70, 100)
# echo "Running simulation for fixed packetsPerSecond=4, nodeSpeed=20, varying nNodes..."

./ns3 run "scratch/manet-routing-compare --protocol=RAODV --nNodes=20 --packetsPerSecond=$PACKET_RATE --nodeSpeed=$NODE_SPEED --CSVfileName=$CSV_FILE_NODE_COUNT"
./ns3 run "scratch/manet-routing-compare --protocol=RAODV --nNodes=40 --packetsPerSecond=$PACKET_RATE --nodeSpeed=$NODE_SPEED --CSVfileName=$CSV_FILE_NODE_COUNT"
./ns3 run "scratch/manet-routing-compare --protocol=RAODV --nNodes=70 --packetsPerSecond=$PACKET_RATE --nodeSpeed=$NODE_SPEED --CSVfileName=$CSV_FILE_NODE_COUNT"
./ns3 run "scratch/manet-routing-compare --protocol=RAODV --nNodes=100 --packetsPerSecond=$PACKET_RATE --nodeSpeed=$NODE_SPEED --CSVfileName=$CSV_FILE_NODE_COUNT"


# 3. For fixed nNodes=50 and nodeSpeed=20, vary packetsPerSecond (100, 200, 300, 400)
echo "Running simulation for fixed nNodes=50, nodeSpeed=20, varying packetsPerSecond..."

./ns3 run "scratch/manet-routing-compare --protocol=RAODV --nNodes=$NODES --packetsPerSecond=100 --nodeSpeed=$NODE_SPEED --CSVfileName=$CSV_FILE_PACKET_RATE"
./ns3 run "scratch/manet-routing-compare --protocol=RAODV --nNodes=$NODES --packetsPerSecond=200 --nodeSpeed=$NODE_SPEED --CSVfileName=$CSV_FILE_PACKET_RATE"
./ns3 run "scratch/manet-routing-compare --protocol=RAODV --nNodes=$NODES --packetsPerSecond=300 --nodeSpeed=$NODE_SPEED --CSVfileName=$CSV_FILE_PACKET_RATE"
./ns3 run "scratch/manet-routing-compare --protocol=RAODV --nNodes=$NODES --packetsPerSecond=400 --nodeSpeed=$NODE_SPEED --CSVfileName=$CSV_FILE_PACKET_RATE"

echo "Simulation completed for all combinations. Results saved in respective CSV files."