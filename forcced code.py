import asyncio
from asyncua import Client, ua

async def main():
    # Create a client and connect to the OPC UA server
    client = Client(url="opc.tcp://192.168.10.1:4840/GFUnitServer")
    await client.connect()

    try:
        # Set security with SecurityPolicyBasic256Sha256
        await client.set_security(
            mode=ua.MessageSecurityMode.SignAndEncrypt,
            policy=ua.SecurityPolicyBasic256Sha256
        )

        # Your OPC UA operations here
        # For example, read a node value
        node = client.get_node("ns=2;i=2")
        value = await node.read_value()
        print("Value:", value)

    finally:
        # Disconnect from the OPC UA server
        await client.disconnect()

# Run the main function
if __name__ == "__main__":
    asyncio.run(main())
