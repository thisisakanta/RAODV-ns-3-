import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

# Read the data
file_path = "simulation_results_raodv.csv"  # Update with your CSV file path
columns = ["nWifis", "nodeSpeed", "packetsPerSecond", "avgThroughput", "PDR", "PacketDropRatio", "avgDelay"]
data = pd.read_csv(file_path, names=columns)
data_aodv = pd.read_csv("simulation_results.csv", names=columns)

# Function to plot and save a single graph
def plot_and_save( x_col, y_col, x_label, y_label, title,i,f,pdf):
    print(pd.to_numeric(np.array(data[1:5][y_col])));
    
    plt.plot(np.array(pd.to_numeric(data[i:f][x_col])), pd.to_numeric(np.array(data[i:f][y_col])),marker='o',linestyle='-', label="RAODV", color="blue")
    plt.plot(np.array(pd.to_numeric(data_aodv[i:f][x_col])), pd.to_numeric(np.array(data_aodv[i:f][y_col])),marker='o',linestyle='-', label="AODV", color="orange")

   
    plt.title(title)
    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.grid(True)
    pdf.savefig()
   
    plt.legend()
    plt.close()
    # Save the current figure to the PDF  # Close the figure to prevent overlap in subsequent plots
pdf_filename = "simulation_results_individual.pdf"
with PdfPages(pdf_filename) as pdf:
    # Throughput vs NumNodes
    plot_and_save( "nodeSpeed", "avgThroughput", "nodeSpeed", "Throughput (kb/S)",
                  "Throughput(kb/S) vs nodeSpeed",1,5, pdf)
   
    
    
    plot_and_save( "nodeSpeed", "avgDelay", "nodeSpeed", "End-to-End Delay (s)",
                   "End-to-End Delay (s) vs NumNodes",1,5, pdf)
    plot_and_save( "nodeSpeed", "PDR", "nodeSpeed", "PDR",
                   "PDR vs NumNodes",1,5, pdf)
    plot_and_save( "nodeSpeed", "PacketDropRatio", "nodeSpeed", "PacketDropRatio",
                   "PacketDropRatio vs NumNodes",1,5, pdf)


    plot_and_save( "nWifis", "avgThroughput", "Nwifis", "Throughput (kb/S)",
                  "Throughput(kb/S) vs nWifis",5,9, pdf)
   
    
    
    plot_and_save( "nWifis", "avgDelay", "Nwifis", "End-to-End Delay (s)",
                   "End-to-End Delay (s) vs Nwifis",5,9, pdf)
    plot_and_save( "nWifis", "PDR", "nwifis", "PDR",
                   "PDR vs nwifis",5,9, pdf)
    plot_and_save( "nWifis", "PacketDropRatio", "Nwifis", "PacketDropRatio",
                   "PacketDropRatio vs Nwifis",5,9, pdf)


    
    plot_and_save( "packetsPerSecond", "avgThroughput", "packetsPerSecond", "Throughput (kb/S)",
                  "Throughput(kb/S) vs packetsPerSecond",9,13, pdf)
   
    
    
    plot_and_save( "packetsPerSecond", "avgDelay", "packetsPerSecond", "End-to-End Delay (s)",
                   "End-to-End Delay (s) vs packetsPerSecond",9,13, pdf)
    plot_and_save( "packetsPerSecond", "PDR", "packetsPerSecond", "PDR",
                   "PDR vs packetsPerSecond",9,13, pdf)
    plot_and_save( "packetsPerSecond", "PacketDropRatio", "packetsPerSecond", "PacketDropRatio",
                   "PacketDropRatio vs packetsPerSecond",9,13, pdf)
    
    
    # # PDR vs NumNodes
    # plot_and_save(data, "nWifis", "PDR", "NumNodes", "Packet Delivery Ratio (PDR)",
    #               "PDR vs NumNodes", pdf)
    
    # # Packet Drop Ratio vs NumNodes
    # plot_and_save(data, "nWifis", "PacketDropRatio", "NumNodes", "Packet Drop Ratio",
    #               "Packet Drop Ratio vs NumNodes", pdf)
    
    # # Throughput vs NodeSpeed
    # plot_and_save(data, "nodeSpeed", "avgThroughput", "Node Speed (m/s)", "Throughput (MB/S)",
    #               "Throughput(MB/S) vs Node Speed", pdf)
    
    # # End-to-End Delay vs NodeSpeed
    # plot_and_save(data, "nodeSpeed", "avgDelay", "Node Speed (m/s)", "End-to-End Delay (ms)",
    #               "End-to-End Delay (ms) vs Node Speed", pdf)
    
    # # PDR vs NodeSpeed
    # plot_and_save(data, "nodeSpeed", "PDR", "Node Speed (m/s)", "Packet Delivery Ratio (PDR)",
    #               "PDR vs Node Speed", pdf)
    
    # # Packet Drop Ratio vs NodeSpeed
    # plot_and_save(data, "nodeSpeed", "PacketDropRatio", "Node Speed (m/s)", "Packet Drop Ratio",
    #               "Packet Drop Ratio vs Node Speed", pdf)
    
    # # Throughput vs PacketsPerSecond
    # plot_and_save(data, "packetsPerSecond", "avgThroughput", "Packets Per Second", "Throughput (MB/S)",
    #               "Throughput(MB/S) vs Packets Per Second", pdf)
    
    # # End-to-End Delay vs PacketsPerSecond
    # plot_and_save(data, "packetsPerSecond", "avgDelay", "Packets Per Second", "End-to-End Delay (ms)",
    #               "End-to-End Delay (ms) vs Packets Per Second", pdf)
    
    # # PDR vs PacketsPerSecond
    # plot_and_save(data, "packetsPerSecond", "PDR", "Packets Per Second", "Packet Delivery Ratio (PDR)",
    #               "PDR vs Packets Per Second", pdf)
    
    # # Packet Drop Ratio vs PacketsPerSecond
    # plot_and_save(data, "packetsPerSecond", "PacketDropRatio", "Packets Per Second", "Packet Drop Ratio",
    #               "Packet Drop Ratio vs Packets Per Second", pdf)

print(f"Graphs saved in {pdf_filename}.")
