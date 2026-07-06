from typing import Dict, List, Optional
from backend.app.nodes.models import ConnectedNode, NodeIdentity, NodeHeartbeat
from backend.app.core.events import EventBus
import time
import structlog

logger = structlog.get_logger(__name__)

class NodeEvents:
    NODE_CONNECTED = "node.connected"
    NODE_DISCONNECTED = "node.disconnected"
    NODE_HEARTBEAT = "node.heartbeat"
    NODE_CONFIG_UPDATED = "node.configuration_updated"

class NodeManager:
    """
    Manages all physical Android devices (Nodes) connected to the KAIRA ecosystem.
    Tracks rooms, capabilities, and heartbeat status.
    """

    def __init__(self, event_bus: EventBus):
        self.event_bus = event_bus
        self.nodes: Dict[str, ConnectedNode] = {}

    def register_node(self, identity: NodeIdentity) -> None:
        node = ConnectedNode(identity=identity, last_seen=time.time(), is_active=True)
        self.nodes[identity.uuid] = node
        logger.info("Node registered", node_id=identity.uuid, name=identity.name, room=identity.room)
        self.event_bus.publish(NodeEvents.NODE_CONNECTED, node_id=identity.uuid)

    def process_heartbeat(self, node_uuid: str, heartbeat: NodeHeartbeat) -> None:
        if node_uuid in self.nodes:
            self.nodes[node_uuid].update_heartbeat(heartbeat)
            self.event_bus.publish(NodeEvents.NODE_HEARTBEAT, node_id=node_uuid, battery=heartbeat.battery_level)
        else:
            logger.warning("Heartbeat received for unregistered node", node_id=node_uuid)

    def get_node_by_room(self, room: str) -> List[ConnectedNode]:
        return [node for node in self.nodes.values() if node.identity.room.lower() == room.lower()]

    def check_node_timeouts(self, timeout_seconds: float = 60.0) -> None:
        now = time.time()
        for uuid, node in self.nodes.items():
            if node.is_active and (now - node.last_seen) > timeout_seconds:
                node.is_active = False
                logger.info("Node disconnected", node_id=uuid, name=node.identity.name)
                self.event_bus.publish(NodeEvents.NODE_DISCONNECTED, node_id=uuid)
