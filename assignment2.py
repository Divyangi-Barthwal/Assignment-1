# assignment 2
import psutil      # To monitor system resources
import time        # To add delay between checks

# Set CPU usage threshold
THRESHOLD = 80  # percentage

print("Monitoring CPU usage... (Press CTRL + C to stop)\n")

try:
    while True:  # Run forever until user presses CTRL+C
        cpu_usage = psutil.cpu_percent(interval=1)  # Check CPU every 1 second
        
        # Check if usage exceeds threshold
        if cpu_usage > THRESHOLD:
            print(f"⚠ Alert! CPU usage exceeds threshold: {cpu_usage}%")
        
        time.sleep(1)  # Wait 1 second before next check

except KeyboardInterrupt:
    print("\nMonitoring stopped by user. 👍")

except Exception as e:
    print(f"Error occ
