import time

signals = ["RED", "YELLOW", "GREEN"]

for cycle in range(1, 4):
    print("\nTraffic Signal Cycle:", cycle)

    for signal in signals:

        print("\nSignal:", signal)

        if signal == "RED":
            print("STOP! Do not move.")

        elif signal == "YELLOW":
            print("WAIT! Get ready.")

        elif signal == "GREEN":
            print("GO! You can move.")

        time.sleep(2)

print("\nTraffic simulation completed!")