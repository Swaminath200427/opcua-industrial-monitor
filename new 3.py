import logging
import asyncio
from asyncua import Client

# Setup logging
logging.basicConfig(level=logging.INFO)
_logger = logging.getLogger('asyncua')

class SubHandler:
    """
    Subscription Handler. To receive events from server for a subscription.
    """
    async def datachange_notification(self, node, val, data):
        _logger.info(f"New data change event on node {node}: {val}")

    async def event_notification(self, event):
        _logger.info(f"New event: {event}")

async def main():
    # URL of the OPC UA server
    url = f"opc.tcp://192.168.10.1:4840/GFUnitServer"

    # Path to the certificate and private key
    certificate_path = "C:/Users/Asus/Desktop/badssl/client_cert.pem"
    private_key_path = "C:/Users/Asus/Desktop/badssl/client_key.pem"

    # Create an OPC UA client
    client = Client(url=url)

    try:
        _logger.info("Setting security")
        await client.set_security("pricol","pricol", 
            "Basic256Sha256",
            certificate_path,
            private_key_path
        )

        _logger.info("Connecting to OPC UA Server")
        await client.connect()

        # Optionally, set the user credentials
        # await client.set_user("username")
        # await client.set_password("password")

        _logger.info("Client connected")

        # Optionally, browse the root node
        root = client.nodes.root
        _logger.info(f"Root node is: {root}")

        objects = client.nodes.objects
        _logger.info(f"Objects node is: {objects}")

        # Browse the server and print out the objects
        children = await objects.get_children()
        for child in children:
            _logger.info(f"Child node: {child}")

        # Optionally, subscribe to a node value change
        handler = SubHandler()
        subscription = await client.create_subscription(500, handler)
        node = client.get_node("ns=2;i=2")  # Change to your specific node
        await subscription.subscribe_data_change(node)

        # Run indefinitely
        while True:
            await asyncio.sleep(1)

    except Exception as e:
        _logger.error(f"Error: {e}")

    finally:
        _logger.info("Disconnecting from OPC UA Server")
        await client.disconnect()

if __name__ == "__main__":
    loop = asyncio.get_event_loop()
    loop.run_until_complete(main())
    loop.close()
