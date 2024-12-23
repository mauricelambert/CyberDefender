# DanaBot

```bash
python3 network_ir_collect.py 205-DanaBot.pcap
```

```json
{
    "Host: portfolio.serveirc.com": "2024-02-14 16:25:54",
    "User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36 Edg/121.0.0.0": "2024-02-14 16:25:54",
    "Path (GET): /login.php": "2024-02-14 16:25:54",
    "Content-Type: application/octet-stream": "2024-02-14 16:25:54",
    "Content-Disposition: attachment;filename=allegato_708.js": "2024-02-14 16:25:54",
    "Server: nginx/1.14.0 (Ubuntu)": "2024-02-14 16:25:54",
    "Status code: 200": "2024-02-14 16:25:54",
    "Host: ocsp.digicert.com": "2024-02-14 16:26:50",
    "User-Agent: Microsoft-CryptoAPI/10.0": "2024-02-14 16:26:50",
    "Path (GET): /MFEwTzBNMEswSTAJBgUrDgMCGgUABBQ50otx%2Fh0Ztl%2Bz8SiPI7wEWVxDlQQUTiJUIBiV5uNu5g%2F6%2BrkS7QYXjzkCEAUZZSZEml49Gjh0j13P68w%3D": "2024-02-14 16:26:50",
    "Content-Type: application/ocsp-response": "2024-02-14 16:26:51",
    "Server: ECAcc (muc/333A)": "2024-02-14 16:26:51",
    "Host: soundata.top": "2024-02-14 16:26:55",
    "User-Agent: Mozilla/4.0 (compatible; MSIE 7.0; Windows NT 10.0; Win64; x64; Trident/7.0; .NET4.0C; .NET4.0E)": "2024-02-14 16:26:55",
    "Path (GET): /resources.dll": "2024-02-14 16:26:55",
    "Server: cloudflare": "2024-02-14 16:26:55",
    "Host: www.msftconnecttest.com": "2024-02-14 16:28:44",
    "User-Agent: Microsoft NCSI": "2024-02-14 16:28:44",
    "Path (GET): /connecttest.txt": "2024-02-14 16:28:44",
    "Content-Type: text/plain": "2024-02-14 16:28:44",
    "Server: No Server": "2024-02-14 16:28:44"
}
```

```json
{
    "source": 49799,
    "ip_source": "10.2.14.101",
    "destination": 80,
    "ip_destination": "188.114.97.3",
    "start": "2024-02-14 16:26:55",
    "index": 9,
    "end": "2024-02-14 16:28:45",
    "reset": false,
    "close": true,
    "ack": true,
    "init": true,
    "packet_count": 9711,
    "size": 11923366,
    "response_files": [
        {
            "filename": "resources.dll",
            "protocol": "HTTP",
            "type": "application/octet-stream",
            "size": 11922432,
            "md5": "e758e07113016aca55d9eda2b0ffeebe",
            "sha1": "8c1e63a01148e20085d418c0b23021bc5eca0709",
            "sha512": "86141f5913b6fdf7e008d082c3a296f0aab803737d84c1847f8136bfa49a049af12528be9f8e21cb77dd574d7562b2704f8b3ce5123a080e368e415f208da70a",
            "close": false
        }
    ]
}
```

```json
{
    "10.2.14.101->188.114.97.3 (TCP/HTTP/HTTPRequest)": "2024-02-14 16:26:55",
    "188.114.97.3->10.2.14.101 (TCP/HTTP/HTTPResponse/Raw)": "2024-02-14 16:26:55",
    "188.114.97.3->10.2.14.101 (TCP/HTTP/Raw)": "2024-02-14 16:26:55",
    "10.2.14.101->20.10.31.115 (TCP/Raw)": "2024-02-14 16:28:06",
    "20.10.31.115->10.2.14.101 (TCP/Raw)": "2024-02-14 16:28:06",
    "20.7.2.167->10.2.14.101 (TCP/Raw)": "2024-02-14 16:28:06",
    "10.2.14.101->195.133.88.98 (TCP/Raw)": "2024-02-14 16:28:31",
    "195.133.88.98->10.2.14.101 (TCP/Raw)": "2024-02-14 16:28:32",
    "10.2.14.101->91.201.67.85 (TCP/Raw)": "2024-02-14 16:28:35"
}
```

```json
{
    "62.173.142.148": "2024-02-14 16:25:54",
    "142.250.186.110": "2024-02-14 16:26:01",
    "13.107.21.239": "2024-02-14 16:26:03",
    "239.255.255.250": "2024-02-14 16:26:04",
    "2.21.22.176": "2024-02-14 16:26:06",
    "51.104.176.40": "2024-02-14 16:26:50",
    "192.229.221.95": "2024-02-14 16:26:50",
    "188.114.97.3": "2024-02-14 16:26:55"
}
```

```python
>>> a = open("1.tcp.response0.login.php", "rb").read()
>>> from hashlib import sha256
>>> sha256(a.splitlines()[1]).hexdigest()
'847b4ad90b1daba2d9117a8e05776f3f902dda593fb1252289538acf476c4268'
>>>
```

 - https://www.virustotal.com/gui/file/847b4ad90b1daba2d9117a8e05776f3f902dda593fb1252289538acf476c4268/detection
     - Matches rule Outbound Network Connection Initiated By Script Interpreter by frack113, Florian Roth (Nextron Systems) at Sigma Integrated Rule Set (GitHub) 
     - trojan.acsogenixx/sload
     - 25 / 62
     - Process and service actions
         - Processes created
             - C:\Windows\System32\wscript.exe C:\Windows\System32\WScript.exe "C:\Users\user\Desktop\708.js"
 - https://www.virustotal.com/gui/file/2597322a49a6252445ca4c8d713320b238113b3b8fd8a2d6fc1088a5934cee0e/detection
     - Matches rule Rundll32 Internet Connection by Florian Roth (Nextron Systems) at Sigma Integrated Rule Set (GitHub) 
     - trojan.danabot/nekark
     - 53 / 71
     - Process and service actions
         - Processes created
             - C:\Windows\SysWOW64\rundll32.exe rundll32.exe "C:\Users\user\Desktop\resources.dll",#1
             - C:\Windows\SysWOW64\rundll32.exe rundll32.exe "C:\Users\user\Desktop\resources.dll",CIrNTzBaPkppGNf
             - C:\Windows\SysWOW64\rundll32.exe rundll32.exe "C:\Users\user\Desktop\resources.dll",CZnIUAAeJ
             - :\Windows\SysWOW64\rundll32.exe rundll32.exe "C:\Users\user\Desktop\resources.dll",FxJWXdx
             - C:\Windows\SysWOW64\rundll32.exe rundll32.exe "C:\Users\user\Desktop\resources.dll",GbmgwMEzKpXc
             - C:\Windows\SysWOW64\rundll32.exe rundll32.exe "C:\Users\user\Desktop\resources.dll",HipXGmygXapBRYfa
             - C:\Windows\SysWOW64\rundll32.exe rundll32.exe "C:\Users\user\Desktop\resources.dll",IYfRriwGvbgbXBXReH
             - C:\Windows\SysWOW64\rundll32.exe rundll32.exe "C:\Users\user\Desktop\resources.dll",LKSMdMaTT
             - C:\Windows\SysWOW64\rundll32.exe rundll32.exe "C:\Users\user\Desktop\resources.dll",NpZatICsK
             - C:\Windows\SysWOW64\rundll32.exe rundll32.exe "C:\Users\user\Desktop\resources.dll",SOdCGqnNtDWyDo
             - C:\Windows\SysWOW64\rundll32.exe rundll32.exe "C:\Users\user\Desktop\resources.dll",UAyCqwHRBMHCdHlVz
             - C:\Windows\SysWOW64\rundll32.exe rundll32.exe "C:\Users\user\Desktop\resources.dll",ZfDMgndWxjR
             - C:\Windows\SysWOW64\rundll32.exe rundll32.exe "C:\Users\user\Desktop\resources.dll",iBZHcoeoarRd
             - C:\Windows\SysWOW64\rundll32.exe rundll32.exe "C:\Users\user\Desktop\resources.dll",jERKotJBwfw
             - C:\Windows\SysWOW64\rundll32.exe rundll32.exe "C:\Users\user\Desktop\resources.dll",nkYPRlgSTnlUkuDTW
             - C:\Windows\SysWOW64\rundll32.exe rundll32.exe "C:\Users\user\Desktop\resources.dll",rtVNQhSpgienExR
             - C:\Windows\SysWOW64\rundll32.exe rundll32.exe "C:\Users\user\Desktop\resources.dll",start
             - C:\Windows\SysWOW64\rundll32.exe rundll32.exe "C:\Users\user\Desktop\resources.dll",uMRRtkuQVecTfq
             - C:\Windows\SysWOW64\rundll32.exe rundll32.exe "C:\Users\user\Desktop\resources.dll",ukniOqaVKgeX
             - C:\Windows\SysWOW64\rundll32.exe rundll32.exe "C:\Users\user\Desktop\resources.dll",yVmJFl
             - C:\Windows\SysWOW64\rundll32.exe rundll32.exe C:\Users\user\Desktop\resources.dll,CIrNTzBaPkppGNf
             - C:\Windows\SysWOW64\rundll32.exe rundll32.exe C:\Users\user\Desktop\resources.dll,CZnIUAAeJ
             - C:\Windows\SysWOW64\rundll32.exe rundll32.exe C:\Users\user\Desktop\resources.dll,FxJWXdx
 - https://www.virustotal.com/gui/ip-address/51.104.176.40
 - https://www.virustotal.com/gui/ip-address/62.173.142.148
 - https://www.virustotal.com/gui/ip-address/188.114.97.3
 - https://www.virustotal.com/gui/ip-address/195.133.88.98

1. What is the malicious file name used for initial access ? allegato_708.js
2. What is the sha256 hash of the file used for initial access ? 847b4ad90b1daba2d9117a8e05776f3f902dda593fb1252289538acf476c4268
3. What is the process used to execute the malicious file ? WScript.exe
4. What is the extension of the second malicious file used by the attacker ? .dll
5. What is the extension of the second malicious file used by the attacker ? e758e07113016aca55d9eda2b0ffeebe
6. What is the IP address used by the attacker in initial access ? 62.173.146.41
7. What is the last malicious IP address in the PCAP that is known to be used as CnC by DanaBot ? 91.201.67.85