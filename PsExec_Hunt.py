from scapy.all import *
from collections import Counter

load_layer('http')
load_layer('smb')
load_layer('smb2')
load_layer('ntlm')
load_layer('gssapi')

packets = sniff(offline="psexec-hunt.pcapng")

c = Counter()

for packet in packets:
    if packet.haslayer(IP):
        c[packet[IP].src] += 1
        if packet.haslayer(TCP):
            c[packet[IP].src + ":" + str(packet[TCP].dport) + "/tcp"] += 1
        elif packet.haslayer(UDP):
            c[packet[IP].src + ":" + str(packet[UDP].dport) + "/udp"] += 1

c # Counter({'10.0.0.130': 20374, '10.0.0.133': 19047, '10.0.0.131': 631, '10.0.0.130:445/tcp': 599, '10.0.0.132': 204, '10.0.0.132:53/tcp': 204, '10.0.0.133:49696/tcp': 63, '10.0.0.1': 42, '10.0.0.1:57621/udp': 27, '10.0.0.130:49669/tcp': 25, '10.0.0.130:135/tcp': 20, '10.0.0.131:49707/tcp': 18, '10.0.0.131:49711/tcp': 17, '10.0.0.130:80/tcp': 15, '10.0.0.1:3702/udp': 14, '10.0.0.131:49703/tcp': 13, '10.0.0.133:49698/tcp': 5, '10.0.0.131:49702/tcp': 5, '10.0.0.131:49706/tcp': 5, '10.0.0.131:49710/tcp': 5, '10.0.0.131:138/udp': 4, '10.0.0.133:49697/tcp': 3, '10.0.0.131:49705/tcp': 3, '10.0.0.131:49709/tcp': 3, '10.0.0.131:49713/tcp': 3, '10.0.0.133:49700/tcp': 2, '10.0.0.254': 1, '10.0.0.254:68/udp': 1, '10.0.0.131:5355/udp': 1, '10.0.0.130:138/udp': 1, '10.0.0.133:49699/tcp': 1, '10.0.0.131:49701/tcp': 1, '10.0.0.131:49704/tcp': 1, '10.0.0.131:49708/tcp': 1, '10.0.0.131:49712/tcp': 1})

smb_packets = [x for x in packets if x.haslayer(SMB_Header) or x.haslayer(SMB2_Header)]
smb_ssr_packets = [x for x in smb_packets if x.haslayer(SMB2_Header) and x[SMB2_Header].Command == 1 and x.haslayer(SMB2_Session_Setup_Response)]
for packet in smb_ssr_packets:
    if packet[SMB2_Session_Setup_Response].Buffer:
        for buffer in packet[SMB2_Session_Setup_Response].Buffer:
            if buffer[0] == 'Security' and getattr(buffer[1], 'token', None):
                if buffer[1].token.responseToken:
                    for payload in buffer[1].token.responseToken.value.Payload:
                        if payload[0] == "TargetName":
                            print(payload[1])

'''
SALES-PC
MARKETING-PC
MARKETING-PC
MARKETING-PC
MARKETING-PC
'''

smb_ssr_packets = [x for x in smb_packets if x.haslayer(SMB2_Header) and x[SMB2_Header].Command == 1 and x.haslayer(SMB2_Session_Setup_Request)]
smb_auth_packets = [x for x in smb_ssr_packets for y in x[SMB2_Session_Setup_Request].Buffer if y[0] == 'NTLM_AUTHENTICATE_V2']

for packet in smb_auth_packets:
    for payload in packet[NTLM_AUTHENTICATE_V2].Payload:
        print(payload)
        if payload[0] == 'UserName':
            print(payload[1])


for packet in smb_ssr_packets:
    if packet[SMB2_Session_Setup_Request].Buffer:
        for buffer in packet[SMB2_Session_Setup_Request].Buffer:
            if buffer[0] == 'SecurityBlob' and getattr(buffer[1], 'token', None):
                if buffer[1].token.responseToken and buffer[1].token.responseToken.value.val.startswith(b'NTLMSSP'):
                    auth = NTLM_AUTHENTICATE_V2(buffer[1].token.responseToken.value.val)
                    for payload in auth.Payload:
                        if payload[0] == 'UserName':
                            print(payload[1])

'''
ssales
jdoe
IEUser
IEUser
IEUser
'''

smb_cr_packets = [x for x in smb_packets if x.haslayer(SMB2_Header) and x[SMB2_Header].Command == 5 and x.haslayer(SMB2_Create_Request)]

for packet in smb_cr_packets:
    for buffer in packet[SMB2_Create_Request].Buffer:
        if buffer[0] == 'Name':
            print(buffer[1])

'''
PSEXESVC.exe
PSEXEC-HR-PC-1C6C5D14.key
PSEXESVC
PSEXEC-HR-PC-1C6C5D14.key
PSEXESVC-HR-PC-7980-stdin
PSEXESVC-HR-PC-7980-stdout
PSEXESVC-HR-PC-7980-stderr
PSEXESVC.exe
PSEXESVC.exe
PSEXESVC.exe
PSEXEC-HR-PC-1C6C5D14.key
PSEXESVC.exe
PSEXEC-HR-PC-8FF87B23.key
PSEXESVC
PSEXEC-HR-PC-8FF87B23.key
PSEXESVC-HR-PC-4080-stdin
PSEXESVC-HR-PC-4080-stdout
PSEXESVC-HR-PC-4080-stderr
PSEXESVC.exe
PSEXESVC.exe
PSEXEC-HR-PC-AF58F077.key
PSEXESVC
PSEXEC-HR-PC-AF58F077.key
PSEXESVC-HR-PC-2660-stdin
PSEXESVC-HR-PC-2660-stdout
PSEXESVC-HR-PC-2660-stderr
PSEXESVC.exe
PSEXESVC.exe
PSEXEC-HR-PC-CF174DD5.key
PSEXESVC
PSEXEC-HR-PC-CF174DD5.key
PSEXESVC-HR-PC-3348-stdin
PSEXESVC-HR-PC-3348-stdout
PSEXESVC-HR-PC-3348-stderr
PSEXESVC.exe
PSEXESVC.exe
'''

smb_tree_packets = [x for x in smb_packets if x.haslayer(SMB2_Header) and x[SMB2_Header].Command == 3 and x.haslayer(SMB2_Tree_Connect_Request)]

for packet in smb_tree_packets:
    for buffer in packet[SMB2_Tree_Connect_Request].Buffer:
        if buffer[0] == "Path":
            print(buffer[1])

r"""
\\10.0.0.133\IPC$
\\10.0.0.133\ADMIN$
\\10.0.0.133\ADMIN$
\\10.0.0.131\ADMIN$
\\10.0.0.131\IPC$
\\10.0.0.131\ADMIN$
\\10.0.0.131\IPC$
\\10.0.0.131\ADMIN$
\\10.0.0.131\IPC$
"""

"""
1. In order to effectively trace the attacker's activities within our network, can you determine the IP address of the machine where the attacker initially gained access ? 10.0.0.130
2. To fully comprehend the extent of the breach, can you determine the machine's hostname to which the attacker first pivoted ? Sales-PC
3. After identifying the initial entry point, it's crucial to understand how far the attacker has moved laterally within our network. Knowing the username of the account the attacker used for authentication will give us insights into the extent of the breach. What is the username utilized by the attacker for authentication ? ssales
4. After figuring out how the attacker moved within our network, we need to know what they did on the target machine. What's the name of the service executable the attacker set up on the target ? psexesvc.exe
5. We need to know how the attacker installed the service on the compromised machine to understand the attacker's lateral movement tactics. This can help identify other affected systems. Which network share was used by PsExec to install the service on the target machine ? ADMIN$
6. We must identify the network share used to communicate between the two machines. Which network share did PsExec use for communication ? IPC$
7. Now that we have a clearer picture of the attacker's activities on the compromised machine, it's important to identify any further lateral movement. What is the machine's hostname to which the attacker attempted to pivot within our network ? Marketing-PC
"""