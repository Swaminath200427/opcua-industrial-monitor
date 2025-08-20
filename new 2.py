import logging
import asyncio
from asyncua import Client

async def connect_to_opcua_server(ip_address, port, username, password, policy, mode, certificate_path, private_key_path):
        while True:
            try:
                url = f"opc.tcp://{ip_address}:{port}"
                client = Client(url)
                
                # Set security string
                security_string = f"{policy},{mode},{certificate_path},{private_key_path}"
                await client.set_security_string(security_string)

                # Authentication
                client.set_user(username)
                client.set_password(password)

                # Connect to OPC UA server
                await client.connect()
                logging.info(f"Connected to OPC UA server at: {url}")
                return client
            except Exception as e:
                logging.error(f"Error connecting to OPC UA server: {e}")
                await asyncio.sleep(5)  # Wait for 5 seconds before retrying

async def browse_and_read_nodes(client):
        try:
            # Your browsing and reading logic here
            root_node = await client.nodes.root
            objects_node = await root_node.get_child("0:Objects")
            # Continue with your browsing and reading logic...
        except Exception as e:
            logging.error(f"Error browsing and reading nodes: {e}")

async def main():
        logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

        ip_address = "192.168.10.1"
        port = 4840
        username = "pricol"
        password = "pricol"
        policy = "Basic256Sha256"
        mode = "SignAndEncrypt"
        certificate_path = "C:/Users/Asus/Desktop/badssl/badssl.com-client.pem"  # Update with the correct path
        private_key_path = "C:/Users/Asus/Desktop/badssl/badssl.com-client-private.key.pem"  # Update with the correct path

        client = await connect_to_opcua_server(ip_address, port, username, password, policy, mode, certificate_path, private_key_path)
        if client is None:
            logging.error("Failed to connect to OPC UA server.")
            return

        await browse_and_read_nodes(client)

        try:
            await client.disconnect()
            logging.info("Disconnected from OPC UA server.")
        except Exception as e:
            logging.error(f"Error disconnecting from OPC UA server: {e}")

if __name__ == "__main__":
        asyncio.run(main())                                                                                      
