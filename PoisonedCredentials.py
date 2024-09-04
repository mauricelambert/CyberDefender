from scapy.all import *
from collections import Counter

classes_responses = (
    (NBNSNodeStatusResponse, ("NODE_NAME",)),
    (NBNSQueryResponse, ("RR_NAME",), ("ADDR_ENTRY",)),
    (LLMNRResponse, ("qd", "qname"), ("an", "rrname"), ("an", "rdata")),
)

classes_requests = (
    NBNSNodeStatusRequest,
    (NBNSQueryRequest, "QUESTION_NAME"),
    NBNSHeader,
    (LLMNRQuery, "qd", "qname"),
)

classes = (
    *tuple(c[0] if isinstance(c, tuple) else c for c in classes_responses),
    *tuple(c[0] if isinstance(c, tuple) else c for c in classes_requests),
    DNS,
)

packets = sniff(offline="poisoned_credentials.pcap")

all_ = Counter()
requests_counter = Counter()
responses_counter = Counter()
requests = []
responses = []

for packet in packets:
    for class_ in classes_responses:
        attributes_group = []
        if isinstance(class_, tuple):
            class_, *attributes_group = class_
        if packet.haslayer(class_):
            responses_counter[(packet[IP].src, class_.__name__)] += 1
            attributes_response = []
            for attributes in attributes_group:
                object_ = packet[class_]
                for attribute in attributes:
                    object_ = getattr(object_, attribute)
                attributes_response.append(object_)
            if attributes_group:
                responses.append((packet[IP].src, attributes_response))
    for class_ in classes_requests:
        attributes = []
        if isinstance(class_, tuple):
            class_, *attributes = class_
        if packet.haslayer(class_):
            requests_counter[(packet[IP].src, class_.__name__)] += 1
            object_ = packet[class_]
            for attribute in attributes:
                object_ = getattr(object_, attribute)
            if attributes:
                requests.append((packet[IP].src, object_))
    for class_ in classes:
        if packet.haslayer(class_):
            all_[(packet[IP].src, class_.__name__)] += 1

print(all_)
print(requests_counter)
print(responses_counter)
print(requests)
print(responses)

'''
Counter({('192.168.232.215', 'DNS'): 16, ('192.168.232.215', 'LLMNRResponse'): 16, ('192.168.232.162', 'DNS'): 8, ('192.168.232.162', 'LLMNRQuery'): 8, ('192.168.232.176', 'NBNSHeader'): 8, ('192.168.232.176', 'DNS'): 8, ('192.168.232.176', 'LLMNRQuery'): 8, ('192.168.232.215', 'NBNSQueryResponse'): 6, ('192.168.232.215', 'NBNSHeader'): 6, ('192.168.232.176', 'NBNSQueryRequest'): 5, ('192.168.232.148', 'NBNSQueryResponse'): 3, ('192.168.232.148', 'NBNSHeader'): 3, ('192.168.232.162', 'NBNSQueryRequest'): 1, ('192.168.232.162', 'NBNSHeader'): 1})
Counter({('192.168.232.162', 'LLMNRQuery'): 8, ('192.168.232.176', 'NBNSHeader'): 8, ('192.168.232.176', 'LLMNRQuery'): 8, ('192.168.232.215', 'NBNSHeader'): 6, ('192.168.232.176', 'NBNSQueryRequest'): 5, ('192.168.232.148', 'NBNSHeader'): 3, ('192.168.232.162', 'NBNSQueryRequest'): 1, ('192.168.232.162', 'NBNSHeader'): 1})
Counter({('192.168.232.215', 'LLMNRResponse'): 16, ('192.168.232.215', 'NBNSQueryResponse'): 6, ('192.168.232.148', 'NBNSQueryResponse'): 3})
[('192.168.232.162', b'FILESHAARE     '), ('192.168.232.162', b'fileshaare.'), ('192.168.232.162', b'fileshaare.'), ('192.168.232.162', b'fileshaare.'), ('192.168.232.162', b'fileshaare.'), ('192.168.232.162', b'fileshaare.'), ('192.168.232.162', b'fileshaare.'), ('192.168.232.162', b'fileshaare.'), ('192.168.232.162', b'fileshaare.'), ('192.168.232.176', b'CYBERCACTUS    '), ('192.168.232.176', b'CYBERCACTUS    '), ('192.168.232.176', b'CYBERCACTUS    '), ('192.168.232.176', b'CYBERCACTUS    '), ('192.168.232.176', b'PRINETR        '), ('192.168.232.176', b'prinetr.'), ('192.168.232.176', b'prinetr.'), ('192.168.232.176', b'prinetr.'), ('192.168.232.176', b'prinetr.'), ('192.168.232.176', b'prinetr.'), ('192.168.232.176', b'prinetr.'), ('192.168.232.176', b'prinetr.'), ('192.168.232.176', b'prinetr.')]
[('192.168.232.215', [b'FILESHAARE     ', [<NBNS_ADD_ENTRY  G=Unique name OWNER_NODE_TYPE=B node UNUSED=Unused NB_ADDRESS=192.168.232.215 |>]]), ('192.168.232.215', [b'fileshaare.', b'fileshaare.', '192.168.232.215']), ('192.168.232.215', [b'fileshaare.', b'fileshaare.', 'fe80::c0a9:714f:8ea7:3313']), ('192.168.232.215', [b'fileshaare.', b'fileshaare.', '192.168.232.215']), ('192.168.232.215', [b'fileshaare.', b'fileshaare.', 'fe80::c0a9:714f:8ea7:3313']), ('192.168.232.215', [b'fileshaare.', b'fileshaare.', '192.168.232.215']), ('192.168.232.215', [b'fileshaare.', b'fileshaare.', 'fe80::c0a9:714f:8ea7:3313']), ('192.168.232.215', [b'fileshaare.', b'fileshaare.', '192.168.232.215']), ('192.168.232.215', [b'fileshaare.', b'fileshaare.', 'fe80::c0a9:714f:8ea7:3313']), ('192.168.232.148', [b'CYBERCACTUS    ', [<NBNS_ADD_ENTRY  G=Unique name OWNER_NODE_TYPE=B node UNUSED=Unused NB_ADDRESS=192.168.232.148 |>]]), ('192.168.232.215', [b'CYBERCACTUS    ', [<NBNS_ADD_ENTRY  G=Unique name OWNER_NODE_TYPE=B node UNUSED=Unused NB_ADDRESS=192.168.232.215 |>]]), ('192.168.232.148', [b'CYBERCACTUS    ', [<NBNS_ADD_ENTRY  G=Unique name OWNER_NODE_TYPE=B node UNUSED=Unused NB_ADDRESS=192.168.232.148 |>]]), ('192.168.232.215', [b'CYBERCACTUS    ', [<NBNS_ADD_ENTRY  G=Unique name OWNER_NODE_TYPE=B node UNUSED=Unused NB_ADDRESS=192.168.232.215 |>]]), ('192.168.232.148', [b'CYBERCACTUS    ', [<NBNS_ADD_ENTRY  G=Unique name OWNER_NODE_TYPE=B node UNUSED=Unused NB_ADDRESS=192.168.232.148 |>]]), ('192.168.232.215', [b'CYBERCACTUS    ', [<NBNS_ADD_ENTRY  G=Unique name OWNER_NODE_TYPE=B node UNUSED=Unused NB_ADDRESS=192.168.232.215 |>]]), ('192.168.232.215', [b'CYBERCACTUS    ', [<NBNS_ADD_ENTRY  G=Unique name OWNER_NODE_TYPE=B node UNUSED=Unused NB_ADDRESS=192.168.232.215 |>]]), ('192.168.232.215', [b'PRINETR        ', [<NBNS_ADD_ENTRY  G=Unique name OWNER_NODE_TYPE=B node UNUSED=Unused NB_ADDRESS=192.168.232.215 |>]]), ('192.168.232.215', [b'prinetr.', b'prinetr.', '192.168.232.215']), ('192.168.232.215', [b'prinetr.', b'prinetr.', 'fe80::c0a9:714f:8ea7:3313']), ('192.168.232.215', [b'prinetr.', b'prinetr.', '192.168.232.215']), ('192.168.232.215', [b'prinetr.', b'prinetr.', 'fe80::c0a9:714f:8ea7:3313']), ('192.168.232.215', [b'prinetr.', b'prinetr.', '192.168.232.215']), ('192.168.232.215', [b'prinetr.', b'prinetr.', 'fe80::c0a9:714f:8ea7:3313']), ('192.168.232.215', [b'prinetr.', b'prinetr.', '192.168.232.215']), ('192.168.232.215', [b'prinetr.', b'prinetr.', 'fe80::c0a9:714f:8ea7:3313'])]
'''

smb_packets = [x for x in packets if x.haslayer(SMB_Header) or x.haslayer(SMB2_Header)]
smb_ssr_packets = [x for x in smb_packets if x.haslayer(SMB2_Header) and x[SMB2_Header].Command == 1 and x.haslayer(SMB2_Session_Setup_Request)]

for packet in smb_ssr_packets:
    if packet[SMB2_Session_Setup_Request].Buffer:
        for buffer in packet[SMB2_Session_Setup_Request].Buffer:
            if buffer[0] == 'Security' and getattr(buffer[1], 'token', None):
                if buffer[1].token.responseToken and buffer[1].token.responseToken.value.val.startswith(b'NTLMSSP'):
                    auth = NTLM_AUTHENTICATE_V2(buffer[1].token.responseToken.value.val)
                    for payload in auth.Payload:
                        if payload[0] == 'UserName':
                            print(payload[1])

'''
janesmith
'''

smb_ssr_packets = [x for x in smb_packets if x.haslayer(SMB2_Header) and x[SMB2_Header].Command == 1 and x.haslayer(SMB2_Session_Setup_Response)]
for packet in smb_ssr_packets:
    if packet[SMB2_Session_Setup_Response].Buffer:
        for buffer in packet[SMB2_Session_Setup_Response].Buffer:
            if buffer[0] == 'Security' and getattr(buffer[1], 'token', None):
                if buffer[1].token.responseToken:
                    for payload in buffer[1].token.responseToken.value.Payload:
                        if payload[0] == "TargetInfo":
                            for value in payload[1]:
                                print(repr(value).split("AvId=")[1].split()[0], value.Value)
                        if payload[0] == "TargetName":
                            print(payload[1])

"""
1. In the context of the incident described in the scenario, the attacker initiated their actions by taking advantage of benign network traffic from legitimate machines. Can you identify the specific mistyped query made by the machine with the IP address 192.168.232.162 ? fileshaare
2. We are investigating a network security incident. For a thorough investigation, we need to determine the IP address of the rogue machine. What is the IP address of the machine acting as the rogue entity ? 192.168.232.215
3. During our investigation, it's crucial to identify all affected machines. What is the IP address of the second machine that received poisoned responses from the rogue machine ? 192.168.232.176
4. We suspect that user accounts may have been compromised. To assess this, we must determine the username associated with the compromised account. What is the username of the account that the attacker compromised ? janesmith
5. As part of our investigation, we aim to understand the extent of the attacker's activities. What is the hostname of the machine that the attacker accessed via SMB ? AccountingPC
"""