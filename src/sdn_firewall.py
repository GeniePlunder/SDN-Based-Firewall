from pox.core import core
import pox.openflow.libopenflow_01 as of
from pox.lib.addresses import IPAddr

# Initialize the logger to maintain logs of blocked packets
log = core.getLogger()

class Firewall(object):
    def __init__(self):
        # Listen for connections and packet events from the switches 
        core.openflow.addListeners(self)

    def _handle_PacketIn(self, event):
        """
        Logic to handle packet_in events and implement match+action logic. 
        """
        packet = event.parsed
        
        # Look for IPv4 traffic specifically [cite: 102, 117]
        ip_packet = packet.find('ipv4')
        
        if ip_packet is not None:
            # RULE: Block traffic between h1 (10.0.0.1) and h3 (10.0.0.3)
            # This demonstrates rule-based filtering (IP/MAC/port).
            if ip_packet.srcip == IPAddr("10.0.0.1") and ip_packet.dstip == IPAddr("10.0.0.3"):
                
                # Maintain logs of blocked packets
                log.info("!!! FIREWALL BLOCK !!! SRC: %s -> DST: %s", ip_packet.srcip, ip_packet.dstip)
                
                # Create OpenFlow Flow Modification message to install a drop rule [cite: 284]
                msg = of.ofp_flow_mod()
                
                # Match-action rule design: Define the match criteria [cite: 280, 285, 314]
                msg.match = of.ofp_match.from_packet(packet)
                
                # Optional: Set a timeout so the rule doesn't stay in the switch forever [cite: 314]
                msg.idle_timeout = 60 
                
                # Action: Leaving the 'actions' list empty triggers a DROP rule in OpenFlow
                event.connection.send(msg)
                
                # Halt the event so it isn't processed by other modules (like l2_learning) 
                event.halt = True
                return

def launch():
    """
    Registers the firewall component with the POX core.
    """
    core.registerNew(Firewall)
