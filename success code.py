import logging
from opcua import Client, ua
import getpass

def connect_to_server(ip_address, port, username, password, timeout=10):
    try:
        server_url = f"opc.tcp://{ip_address}:{port}"
        client = Client(server_url, timeout=timeout)
        
        # Set user credentials
        client.set_user(username)
        client.set_password(password)
        
        client.connect()
        logging.info(f"Connected to OPC UA server at: {server_url}")
        return client
    except TimeoutError as te:
        logging.error(f"Connection timed out while connecting to {server_url}: {te}")
    except Exception as e:
        logging.error(f"Error connecting to OPC UA server: {e}")
    return None

def browse_and_read_nodes(client):
    try:
        root_node = client.get_root_node()
        objects_node = root_node.get_child(["0:Objects"])

        nodes_to_read = []
        browse_nodes(objects_node, nodes_to_read)

        for node_id in nodes_to_read:
            read_node_value(client, node_id)
    except Exception as e:
        logging.error(f"Error browsing and reading nodes: {e}")

def browse_nodes(node, nodes_to_read):
    try:
        for child_node in node.get_children():
            nodes_to_read.append(child_node.nodeid)
            browse_nodes(child_node, nodes_to_read)
    except Exception as e:
        logging.error(f"Error browsing nodes: {e}")

def read_node_value(client, node_id):
    try:
        node = client.get_node(node_id)
        value = node.get_value()
        logging.info(f"Value of node {node_id}: {value}")
    except ua.UaStatusCodeError as ua_err:
        logging.error(f"UA Status Code Error reading node value: {ua_err}")
    except Exception as e:
        logging.error(f"Error reading node value: {e}")

def main():
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

    ip_address = "192.168.10.1"
    port = 4840
    timeout = 10

    username = input("Enter username: ")
    password = getpass.getpass("Enter password: ")

    client = connect_to_server(ip_address, port, username, password, timeout)
    if client is None:
        logging.error("Failed to connect to OPC UA server.")
        return

    browse_and_read_nodes(client)

    try:
        client.disconnect()
        logging.info("Disconnected from OPC UA server.")
    except Exception as e:
        logging.error(f"Error disconnecting from OPC UA server: {e}")

if __name__ == "__main__":
    main()
