import random
import time
import threading

class Frame:
    def __init__(self, seq_num, data):
        self.seq_num = seq_num
        self.data = data

class Network:
    def __init__(self, loss_prob=0.1, delay=0.5):
        self.loss_prob = loss_prob  # Probability of losing a frame
        self.delay = delay  # Transmission delay in seconds

    def send_frame(self, frame):
        time.sleep(self.delay)
        if random.random() > self.loss_prob:
            return True  # Frame successfully delivered
        else:
            return False  # Frame lost

    def send_ack(self, ack):
        time.sleep(self.delay)
        return True  # Simulating successful ACK delivery

def log_event(event):
    print(f"[{time.strftime('%H:%M:%S')}] {event}")

def stop_and_wait_sender(data, network):
    seq_num = 0
    for chunk in data:
        frame = Frame(seq_num, chunk)
        log_event(f"Sending frame: {frame.seq_num}")
        
        while True:
            if network.send_frame(frame):
                log_event(f"Frame {frame.seq_num} sent successfully.")
                ack = wait_for_ack(frame.seq_num, network)
                if ack == frame.seq_num:
                    log_event(f"ACK {ack} received.")
                    seq_num = 1 - seq_num  # Flip sequence number (0 or 1)
                    break
            else:
                log_event(f"Frame {frame.seq_num} lost. Resending...")

def stop_and_wait_receiver(data_length, network):
    expected_seq_num = 0
    received_data = []
    
    for _ in range(data_length):
        while True:
            frame = receive_frame(network)
            if frame and frame.seq_num == expected_seq_num:
                log_event(f"Received frame {frame.seq_num}. Sending ACK...")
                received_data.append(frame.data)
                network.send_ack(expected_seq_num)
                expected_seq_num = 1 - expected_seq_num  # Flip sequence number
                break
            else:
                log_event(f"Frame error or unexpected sequence. Resending ACK...")
                network.send_ack(1 - expected_seq_num)

def wait_for_ack(expected_seq_num, network):
    # Simulate receiving ACK (in real scenario we would receive it from the network)
    return expected_seq_num  # ACK received for current frame

def receive_frame(network):
    # Simulate receiving a frame (this would come from the network in real scenario)
    seq_num = random.choice([0, 1])  # Randomly return 0 or 1
    return Frame(seq_num, "data")



def go_back_n_sender(data, window_size, network):
    base = 0
    next_seq_num = 0
    window = []

    while base < len(data):
        while next_seq_num < base + window_size and next_seq_num < len(data):
            frame = Frame(next_seq_num, data[next_seq_num])
            log_event(f"Sending frame: {frame.seq_num}")
            if network.send_frame(frame):
                window.append(frame)
                next_seq_num += 1
            else:
                log_event(f"Frame {frame.seq_num} lost.")
        
        ack = wait_for_ack(base, network)
        if ack >= base:
            log_event(f"ACK {ack} received.")
            base = ack + 1
            window = window[ack - base + 1:]  # Slide the window

def go_back_n_receiver(data_length, network):
    expected_seq_num = 0
    received_data = []

    while len(received_data) < data_length:
        frame = receive_frame(network)
        if frame and frame.seq_num == expected_seq_num:
            log_event(f"Received frame {frame.seq_num}. Sending

def selective_repeat_sender(data, window_size, network):
    base = 0
    next_seq_num = 0
    window = {}
    
    while base < len(data):
        while next_seq_num < base + window_size and next_seq_num < len(data):
            frame = Frame(next_seq_num, data[next_seq_num])
            log_event(f"Sending frame: {frame.seq_num}")
            if network.send_frame(frame):
                window[next_seq_num] = frame
                next_seq_num += 1
            else:
                log_event(f"Frame {frame.seq_num} lost.")
        
        ack = wait_for_ack(base, network)
        if ack >= base:
            log_event(f"ACK {ack} received.")
            del window[ack]
            base = min(window.keys(), default=next_seq_num)  # Slide window

def selective_repeat_receiver(data_length, network):
    expected_seq_num = 0
    received_data = []
    buffer = {}

    while len(received_data) < data_length:
        frame = receive_frame(network)
        if frame:
            if frame.seq_num == expected_seq_num:
                log_event(f"Received in-order frame {frame.seq_num}. Sending ACK...")
                received_data.append(frame.data)
                network.send_ack(expected_seq_num)
                expected_seq_num += 1

                # Deliver buffered frames in order
                while expected_seq_num in buffer:
                    received_data.append(buffer.pop(expected_seq_num))
                    expected_seq_num += 1
            elif frame.seq_num > expected_seq_num:
                log_event(f"Out of order frame {frame.seq_num}. Storing in buffer.")
                buffer[frame.seq_num] = frame.data
                network.send_ack(expected_seq_num - 1)
if __name__ == "__main__":
    data = ["frame1", "frame2", "frame3", "frame4"]
    network = Network(loss_prob=0.2, delay=0.5)
    
    # Testing Stop-and-Wait
    sender_thread = threading.Thread(target=stop_and_wait_sender, args=(data, network))
    receiver_thread = threading.Thread(target=stop_and_wait_receiver, args=(len(data), network))

    sender_thread.start()
    receiver_thread.start()

    sender_thread.join()
    receiver_thread.join()
    
   
