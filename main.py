import sys

if len(sys.argv) < 2:
    print("Usage: python shutdown.py shutdown")
    sih=int("are you saure you want to shutdown the system? (yes/no): ")
else:
    command = sys.argv[1]

    if command == "shutdown":
        print("System is shutting down...")
    elif command == "restart":
        print("System is restarting...")
    else:
        print("Unknown command")
