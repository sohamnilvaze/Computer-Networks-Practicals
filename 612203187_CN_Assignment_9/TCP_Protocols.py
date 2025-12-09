import random
import time

class TCP:
    def __init__(self, loss_threshold=0.2):
        self.cwnd = 1   # initial congestion window size
        self.ssthresh = 32  # slow start threshold
        self.loss_threshold = loss_threshold  # simulate packet loss with a threshold

    def simulate_ack(self):
        """Simulate the reception of an ACK (Acknowledgement)."""
        return random.random() > self.loss_threshold  # true if packet not lost

    def tcp_slow_start(self):
        print("Starting TCP Slow Start...")
        while self.cwnd < self.ssthresh:
            if self.simulate_ack():
                print(f"ACK received. Increasing cwnd from {self.cwnd} to {self.cwnd * 2}.")
                self.cwnd *= 2  # double cwnd
            else:
                print(f"Packet loss detected at cwnd {self.cwnd}.")
                self.ssthresh = max(self.cwnd // 2, 1)  # half the cwnd
                self.cwnd = 1  # reset to 1
                print(f"Slow start: Reducing ssthresh to {self.ssthresh}, resetting cwnd to 1.")
                break

    def tcp_aimd(self):
        print("Starting TCP AIMD...")
        while self.cwnd >= self.ssthresh:
            if self.simulate_ack():
                print(f"ACK received. Increasing cwnd by 1 (AIMD) from {self.cwnd} to {self.cwnd + 1}.")
                self.cwnd += 1  # additive increase
            else:
                print(f"Packet loss detected at cwnd {self.cwnd}. AIMD decrease.")
                self.ssthresh = max(self.cwnd // 2, 1)  # half the cwnd
                self.cwnd = 1  # reset to 1
                print(f"AIMD: Reducing ssthresh to {self.ssthresh}, resetting cwnd to 1.")
                break

    def tcp_tahoe(self):
        print("Starting TCP Tahoe...")
        self.tcp_slow_start()
        self.tcp_aimd()

    def tcp_reno(self):
        print("Starting TCP Reno...")
        self.tcp_slow_start()
        while self.cwnd >= self.ssthresh:
            if self.simulate_ack():
                print(f"ACK received. Reno linear increase from {self.cwnd}.")
                self.cwnd += 1  # additive increase (Reno's approach in congestion avoidance)
            else:
                print(f"Packet loss detected at cwnd {self.cwnd}.")
                self.ssthresh = max(self.cwnd // 2, 1)  # half the cwnd
                self.cwnd = self.ssthresh  # Reno sets cwnd to ssthresh after a packet loss
                print(f"Reno: Reducing ssthresh to {self.ssthresh}, cwnd set to ssthresh.")

if __name__ == "__main__":
    tcp_simulator = TCP(loss_threshold=0.15)

    # Simulating TCP variants
    print("TCP Tahoe Simulation:")
    tcp_simulator.tcp_tahoe()
    time.sleep(1)

    print("\nTCP Reno Simulation:")
    tcp_simulator.tcp_reno()
    time.sleep(1)

    print("\nTCP Slow Start Simulation:")
    tcp_simulator.tcp_slow_start()
    time.sleep(1)

    print("\nTCP AIMD Simulation:")
    tcp_simulator.tcp_aimd()
