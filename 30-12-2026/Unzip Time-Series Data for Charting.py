#Unzip Time-Series Data for Charting A monitoring tool returns CPU usage as a list of (timestamp, cpu_percent) tuples. 
# Split them into two separate lists: one for the X-axis (timestamps) and one for the Y-axis (CPU values). 
#expected output Timestamps: ['10:00', '10:05', '10:10'] CPU Usage: [45, 62, 58]
metrics = [("10:00", 45), ("10:05", 62), ("10:10", 58)]
timestamp = []
usages = []
for timestamps, usage in metrics :
    timestamp.append(timestamps)
    usages.append(usage)
print("Timestamps", ":",  timestamp, "usage : ", usages)