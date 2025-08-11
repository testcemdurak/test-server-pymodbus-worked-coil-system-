import time
import logging

from pymodbus.client import ModbusTcpClient

# Configure logging to show the client's actions
logging.basicConfig(level=logging.INFO)
log = logging.getLogger()

# --- Client Configuration ---
# The client will connect to the server running on the same machine (localhost)
# on port 502, which is the standard Modbus TCP port.
CLIENT_HOST = "127.0.0.1"  # Or "localhost"
CLIENT_PORT = 1502
SLAVE_ID = 1
COIL_ADDRESS = 0

def run_client():
    """
    This function creates a synchronous Modbus TCP client that connects
    to a server and toggles a coil's state every 5 seconds.
    """
    # Create the client object.
    client = ModbusTcpClient(host=CLIENT_HOST, port=CLIENT_PORT)

    try:
        log.info(f"Connecting to Modbus server at {CLIENT_HOST}:{CLIENT_PORT}...")
        
        # Attempt to connect to the server.
        if client.connect():
            log.info("Connection successful.")
            coil_state = False  # Initial state for the coil

            # Loop indefinitely to toggle the coil's state
            while True:
                # Toggle the state
                coil_state = not coil_state
                
                log.info(f"Writing to coil {COIL_ADDRESS} (slave ID {SLAVE_ID}). New state: {coil_state}")
                
                # Write the new state to the coil
                write_result = client.write_coil(COIL_ADDRESS, coil_state, device_id=SLAVE_ID)
                
                # Check for errors in the write operation
                if write_result and not write_result.isError():
                    log.info("Write successful.")
                else:
                    log.error(f"Error writing to coil: {write_result}")

                # Wait for 5 seconds before the next loop
                time.sleep(5)
                
        else:
            log.error("Failed to connect to the Modbus server.")
    
    except Exception as e:
        log.error(f"An unexpected error occurred: {e}")
    
    finally:
        # Ensure the client is closed, even if an error occurs
        if client.connected:
            log.info("Closing client connection.")
            client.close()

if __name__ == "__main__":
    run_client()
