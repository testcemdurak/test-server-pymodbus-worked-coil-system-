import logging

from pymodbus.datastore import ModbusSequentialDataBlock, ModbusSlaveContext, ModbusServerContext
from pymodbus.server import StartTcpServer

# Configure logging for better visibility of server activity
logging.basicConfig()
log = logging.getLogger()
log.setLevel(logging.INFO)

def run_server():
    """
    This function sets up and runs a synchronous Modbus TCP server.
    """
    # Create a datastore with a single coil.
    # The ModbusSequentialDataBlock initializes the data, where the first value is the starting address,
    # and the second is a list of initial values. Here, we're creating a single coil at address 0.
    coils = ModbusSequentialDataBlock(0, [False])

    # The datastore is the container for all the data (coils, inputs, registers)
    # The 'co' key refers to the coils.
    # The '1' key is the slave ID.
    store = {1: ModbusSlaveContext(di=None, co=coils, hr=None, ir=None)}

    # Create the server context, which holds the slave contexts for all slave devices.
    # The `single=False` parameter allows for multiple slave devices.
    context = ModbusServerContext(slaves=store, single=False)

    # Start the Modbus TCP server.
    # The address is a tuple of (host, port).
    # The empty string "" for the host means it will listen on all available network interfaces.
    # We are using port 502, the standard Modbus TCP port.
    log.info("Starting Modbus TCP Server on port 1502 with 1 coil on slave ID 1.")
    StartTcpServer(context=context, address=("", 1502))

if __name__ == "__main__":
    run_server()
