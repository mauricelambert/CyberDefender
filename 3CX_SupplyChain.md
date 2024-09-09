# 3CX Supply Chain

Use `7z` extract *MSZip* archive from `3CXDesktopApp-18.12.416.msi`.

```
>>> from os import listdir
>>> from hashlib import sha256
>>> for filename in listdir():
...     if "." not in filename: real_extension = ""
...     else: real_extension = filename.rsplit(".", maxsplit=1)[1].split("_")[0]
...     real_filename = filename.rsplit(".", maxsplit=1)[0]
...     with open(filename, 'rb') as file:
...         hash_ = sha256(file.read()).hexdigest()
...     print(hash_, f"{real_filename}.{real_extension}")
...
59e1edf4d82fae4978e97512b0331b7eb21dd4b838b850ba46794d9c7a2c0983 3CXDesktopApp-18.12.416.msi
49f650ad4db3cc591a782c71a7c6e92443981c26910b19b874fd95beedc5d865 _.installInfo.json
a60a61bf844bc181d4540c9fac53203250a982e7c3ad6153869f01e19cc36203 _3CXDesktopApp.exe
fad482ded2e25ce9e1dd3d3ecc3227af714bdfbbde04347dbc1b21d6a3670405 _3CXDesktopApp.exe
abfcb8ac6cce1dfc5eee1d870d794e2cd352d1f5aaa226918b7d3d3024d96507 _3CXDesktopApp.VisualElementsManife
abfcb8ac6cce1dfc5eee1d870d794e2cd352d1f5aaa226918b7d3d3024d96507 _3CXDesktopApp.VisualElementsManife
d2c299095dbbd3a3cb2b4639e5b3bd389c691397ffd1a681e586f2cfe0e2ab88 _chrome_100_percent.pak
f49abd81e93a05c1e53c1201a5d3a12f2724f52b6971806c8306b512bf66aa25 _chrome_200_percent.pak
11be1803e2e307b647a8a7e02d128335c448ff741bf06bf52b332e0bbf423b03 _d3dcompiler_47.dll
7986bbaee8940da11ce089383521ab420c443ab7b15ed42aed91fd31ce833896 _ffmpeg.dll
00f755664926fda5fda14b87af41097f6ea4b20154f90be65d73717580db26ee _icudtl.dat
44febbc02e69d492d39e2cd5d025bbf0d81b1889b37725bd700cc0c21e5ba22a _libEGL.dll
7897eb2441975523e3e78dbeabf2d9deba66534c69b6cefbf87ea638ee641ea6 _libGLESv2.dll
1b8b8e268755376e95aaddd0a6881f6f4a4b96787af1b2db158e51958410da5f _LICENSES.chromium.html
5154e165bd6c2cc0cfbcd8916498c7abab0497923bafcd5cb07673fe8480087d _LICENSE_5a9856b5_376c_4790_994f_a65eb20ca04b.
9e0aeb9d58fecc27d43e39c8c433c444b2ce773cc5d510fc676e0ebbcab4bddf _locales_af.pak
4c0129e1023e6e6cb5b71fadd59026d326fec3393463530c2f30fff8aacaaedd _locales_am.pak
ac44c459f86c577f1f510c0b78a8317127522f0d2f80734b6c9ab338d637d4df _locales_ar.pak
cd6701f8b682b6d677ae2010abfb4bfd19555bb42847e2ffddc54e203d50b373 _locales_bg.pak
a40148129ff88aff0ea269ef3ca4fb369e772257655d27dfa29f078270486287 _locales_bn.pak
799ac8c1fa9cdd6a0c2e95057c3fc6b54112fe2aebbb1a159d9dac9d1583ca62 _locales_ca.pak
c06ac5459d735f7ac7ed352d9f100c17749fa2a277af69c25e7afe0b6954d3c0 _locales_cs.pak
6ee55e456d12246a4ea677c30be952adfb3ab57aca428516e35056e41e7828b5 _locales_da.pak
6272ed3d0487149874c9400b6f377fec3c5f0a7675be19f8610a8a1acb751403 _locales_de.pak
82b3fbbdc73f76eaea8595f8587651e12a5f5f73f27badbc7283af9b7072818c _locales_el.pak
7eb6af7620593bdd33cf4a6238e03afbf179097173cbfffdada5b3e25b8f0bbe _locales_en_GB.pak
4221cf9bae4ebea0edc1b0872c24ec708492d4fe13f051d1f806a77fe84ca94d _locales_en_US.pak
e4db8f397cd85fc5575670b3cacfc0c69e4bf07ef54a210e7ae852d2916f1736 _locales_es.pak
e49a13bee7544583d88301349821d21af779ec2ebfca39ee6a129897b20dbbd0 _locales_es_419.pak
f2f66a74b2606565365319511d3c40b6accdde43a0af976f8b6ac12e2d92ec9f _locales_et.pak
890ca9da16efc1efcc97ee406f9efa6a8d288f19a2192f89204bdc467e2868d3 _locales_fa.pak
370164e61142d8609d176ec0cc650540c526156009070563f456bcdb104e9c0f _locales_fi.pak
945c0160938c3bcecda6659a411b33cd55dfac18814bed88575bfd100c53d42e _locales_fil.pak
d641d9d73262ca65a613ee0395204435d6830316dd551f8992407ae77ead4b64 _locales_fr.pak
cd761009ecbd4736b24383f020da05d2e6b9396c67a7ec1f4ac1966943cf9eab _locales_gu.pak
f6d1e2a269783f27b85c2db2ce9286f581ec2e16586ecac476ab5735cd8ae12f _locales_he.pak
de4b369e012831a5ced3ae02e34fd34374348b016274c99911a294de3f9bee5b _locales_hi.pak
3d01f9d2c51efa0c0d8d720dd832493b1b87d2429970396c42cee2199e7bef40 _locales_hr.pak
6edcdaf17483c4b7b74d9c728c3f38d9e4704bfbdb618b578c7ccb6bbe6e824f _locales_hu.pak
fa38d911dec71800d33802441412f20133e960bb316c79161bdc7f78ea1af3d7 _locales_id.pak
75b37965b88933ba32119ebdd13cb98c54300b1e1e312080947eed6a94fc70b0 _locales_it.pak
3849f8b48b034fe6319112eff77b7c9f6a8d7b20cf7bc8400528a0a8458677da _locales_ja.pak
407599a388bc151ccd2561181ea90ff620f4cb5c767317af8ca4748927ba7f35 _locales_kn.pak
de71f906636d2a8f5833a22e92b61161182c53e233b75b302dbe061ed57e9bdc _locales_ko.pak
ec70edca70373390f028aa751a74057fb1c2c583c310492723a228c863007c47 _locales_lt.pak
026e6a4ea0fd11c07375f0532a0756bffef585889a71f33243a116c462b0c684 _locales_lv.pak
01a0e2f809fed45b9b67831202d297c3221077fa2dd84f3b635ab33016a07577 _locales_ml.pak
c09d274406a36f90c75a1daf018c5373d697c42bbc20771a827f62ebe08dab57 _locales_mr.pak
6240e885116732ae850542cab40c80950bf83171c17a84bf02d7df9b1a2a98a4 _locales_ms.pak
ca435b5ca91a253129bde2155592d9c3876005c4ca4389e4ecf97adab9a6de4a _locales_nb.pak
7a7be29044bf2fa9459a90dcce12ed531931660ba680dec8f32ad8a3364d973e _locales_nl.pak
6a97c2ce05545607a59df2f0daef5da71058dc1e1685f26263b7110edc431755 _locales_pl.pak
c17ed07165ec47de5acdfa7e4783af4b417843e5f232e9f38ce02138c8bd1742 _locales_pt_BR.pak
e2e84e23275190865c685e0712530245e35dc63ff82c4e854068494192917f3e _locales_pt_PT.pak
b9fee8754a5307751f197d1968dd02e163dba30f09a36c72f88b63b4ee5bcd26 _locales_ro.pak
3906f069e6e2a3a0235826e9382624e7a4cfba309f00bbd0963ff0c9f2c179fa _locales_ru.pak
e6509f7a6c6b9912f2875c7efa34434ab9562df3cdcaf0546b6370d594ca46fb _locales_sk.pak
ef205cf8911a96d772711675e75bc8df5866ce0d9d44ebb110bc07e4f340ff65 _locales_sl.pak
c3b5c6965affb7f30dcdb5fdb485767e83f3b5d694865a677783c64e3b84934d _locales_sr.pak
080ce56662a0a32a4164ba88f9c5081d7c43dc1908412368a70e789e1adcbf66 _locales_sv.pak
8c58adbff7d672154c6f399ea29b549005460d80679e1f6cf997d95732857c30 _locales_sw.pak
5cabdecd2a89bd97782c13d9f5b24550ea00b28750cdb26a7843af7e75e34b22 _locales_ta.pak
9889b8d2e5f5fc5ed199831954af7b05028ec7a68f448b19ba74d91b97c223d6 _locales_te.pak
c666359fc9fa137f6d7f868ccef01dac8701b457bb6bb51fcd581185d4bc8780 _locales_th.pak
84f08423fc516988761517511d36bf5d3428866965addbf3ef4399a80f8278e8 _locales_tr.pak
d1e07ac8b6a6ce53f06c66241d44407f98a1940259883e143a574f28a2ac170f _locales_uk.pak
34d46d28af3012bb84767a418957f12d877789b88a13ea29b047c7926abafb41 _locales_ur.pak
4c4e69af3d7f7012e3cb19ba386fc69edd0c87ccd9be326dd6db902401d123f3 _locales_vi.pak
bf3fb791392d8044c2cb3552cc974d95adbfc1548eac617c9d2a981505fb89e1 _locales_zh_CN.pak
2a674d423322d1772e97a627f1e291efba5f12b7efd0f174cdc99d1b1b376988 _locales_zh_TW.pak
72349cf4971607c1bc66314069f0c864e8aa4336a663f2afbc2cb7e852465430 _msq.exe
972feab657011b7202f66aa57650fe22559c0c8cb5849a73e4a64fa8e0f2c5c3 _notifications_bindings.node
574c67ecd1d07f863343c2ea2854b2d9b2def23f04ba97b67938e72c67799f66 _resources.pak
55bc980109829d020d61b97f9cf9507c8e5c58d2679325286cf160d9e4db862c _resources_app.asar
a924d9e4237f24cf11f0029d6e0e911efb88b2f793b3a31fe3746bb66961a3ca _robotjs.node
f9c472794aa190e96eac204d6c2d86c9ef63bfd6fef8df69f39b85cf4ad853c0 _snapshot_blob.bin
72349cf4971607c1bc66314069f0c864e8aa4336a663f2afbc2cb7e852465430 _Update.exe
47a8d799b55ba4c7a55498e0876521ad11cc2fa349665b11c715334a77f72b29 _v8_context_snapshot.bin
ba45c563df7587eb3b8bfd17af5a45281ec76dd133d929499139616920dda2ed _version_016fe4ad_de83_456d_8a6e_8af161e67579.
18436e3ffaa5ad29f0fa0daba05cfd99ad6ae2ccc7d6a5bff9d4decd97c0993e _vk_swiftshader.dll
32d83ff113fef532a9f97e0d2831f8656628ab1c99e9060f0332b1532839afd9 _vk_swiftshader_icd.json
1c7fe50af9f2c7722274ee55c28bc1e786effbed15943909d8da8f3492275574 _vulkan_1.dll
>>> 
```

 - https://www.virustotal.com/gui/file/59e1edf4d82fae4978e97512b0331b7eb21dd4b838b850ba46794d9c7a2c0983
    - 42 / 63
    - Popular threat label: trojan.samscissors/dllhijack
    - Threat categories: trojan, pua, dropper
    - Family labels: samscissors, dllhijack, deefface
    - Dates
        - Creation Time:          2023-03-13 06:33:26 UTC
        - Signature Date:         2023-03-13 06:34:00 UTC
        - First Seen In The Wild: 2023-03-29 21:10:08 UTC
        - First Submission:       2023-03-22 06:39:15 UTC
        - Last Submission:        2024-09-08 14:47:40 UTC
        - Last Analysis:          2024-09-09 03:01:37 UTC 
    - MITRE ATT&CK Tactics and Techniques
        - Initial Access TA0001
        - Execution TA0002
        - Persistence TA0003
        - Privilege Escalation TA0004
            - Create or Modify System Process T1543
            - Windows Service T1543.003
                - Creates a software uninstall entry
            - Boot or Logon Autostart Execution T1547
                - Adversaries may configure system settings to automatically execute a program during system boot or logon to maintain persistence or gain higher-level privileges on compromised systems.
            - Registry Run Keys / Startup Folder T1547.001
                - Stores files to the Windows startup directory
                - Creates an autostart registry key
                - Adversaries may achieve persistence by adding a program to a startup folder or referencing it with a Registry run key.
            - Hijack Execution Flow T1574
            - DLL Side-Loading T1574.002
                - Tries to load missing DLLs
        - Defense Evasion TA0005
        - Credential Access TA0006
        - Discovery TA0007
        - Lateral Movement TA0008
        - Collection TA0009
        - Command and Control TA0011
        - Impact TA0034
        - Impact TA0040
    - https://www.virustotal.com/gui/file/7986bbaee8940da11ce089383521ab420c443ab7b15ed42aed91fd31ce833896
        - 58 / 73
        - Popular threat label: trojan.dllhijack/supplychainagent
        - Threat categories: trojan
        - Family labels: dllhijack, supplychainagent, loader
        - MITRE ATT&CK Tactics and Techniques
            - Execution: TA0002
            - Defense Evasion TA0005
            - Obfuscated Files or Information T1027
                - encode data using XOR
                - encode data using ADD XOR SUB operations
                - encode data using Base64
                - encrypt data using RC4 KSA
                - encrypt data using RC4 PRGA
                - reference Base64 string
            - System Binary Proxy Execution T1218
            - Rundll32 T1218.011
                - Runs a DLL by calling functions
            - Virtualization/Sandbox Evasion T1497
                - May sleep (evasive loops) to hinder dynamic analysis
                - Contains medium sleeps (>= 30s)
                - Checks if the current process is being debugged
            - System Checks T1497.001
                - reference anti-VM strings targeting VMWare
            - Debugger Evasion T1622
                - output debug string
            - Discovery TA0007
            - Command and Control TA0011
        - Capabilities
            - linking
            - data-manipulation
            - host-interaction
            - load-code
            - communication
            - executable
            - anti-analysis
                - reference anti-VM strings targeting VMWare
    - https://www.virustotal.com/gui/file/11be1803e2e307b647a8a7e02d128335c448ff741bf06bf52b332e0bbf423b03
        - 47 / 72
        - Popular threat label: trojan.marte/supplychainagent
        - Threat categories: trojan
        - Family labels: marte, supplychainagent, deefface
    - https://www.virustotal.com/gui/file/7ee1ca1d5fd2040ba051cd279b5e297a649e8427f3e5d7d61a9b5a8b96ae7313
        - 40 / 65
        - Popular threat label: trojan.dllhijack/samscissors
        - Threat categories: trojan, pua
        - Family labels: dllhijack, samscissors, deefface
    - https://www.virustotal.com/gui/file/fad482ded2e25ce9e1dd3d3ecc3227af714bdfbbde04347dbc1b21d6a3670405
        - 25 / 73
        - Popular threat label: pua.samscissors
        - Threat categories: pua, trojan
        - Family labels: samscissors
    - https://www.virustotal.com/gui/file/a60a61bf844bc181d4540c9fac53203250a982e7c3ad6153869f01e19cc36203
        - 24 / 71
        - Popular threat label: pua.samscissors
        - Threat categories: pua, trojan
        - Family labels: samscissors
    - Processes tree
        - 1768 - "C:\Windows\system32\msiexec.exe" /I "C:\Users\<USER>\AppData\Local\Temp\setup.msi" /qb ACCEPTEULA=1 LicenseAccepted=1
        - 700 - C:\Windows\system32\services.exe
            - 840 - C:\Windows\system32\svchost.exe -k DcomLaunch -p
                - 4404 - C:\Windows\system32\DllHost.exe /Processid:{133EAC4F-5891-4D04-BADA-D84870380A80}
                - 4476 - C:\Windows\System32\mobsync.exe -Embedding
            - 5260 - C:\Windows\system32\msiexec.exe /V
                - 5848 - C:\Windows\syswow64\MsiExec.exe -Embedding 896714DC228C3F7721EA3A857CAF2FE0
                    - 6132 - "C:\Users\<USER>\AppData\Local\Programs\3CXDesktopApp\3CXDesktopApp.exe"
                        - 5984 - "C:\Users\<USER>\AppData\Local\Programs\3CXDesktopApp\app\3CXDesktopApp.exe"
                            - 476 - "C:\Users\<USER>\AppData\Local\Programs\3CXDesktopApp\app\3CXDesktopApp.exe" --type=utility --utility-sub-type=network.mojom.NetworkService --lang=en-US --service-sandbox-type=none --ignore-certificate-errors=true --ignore-certificate-errors=true --user-data-dir="C:\Users\<USER>\AppData\Roaming\3CXDesktopApp" --standard-schemes=voipc --enable-sandbox --secure-schemes=voipc --bypasscsp-schemes --cors-schemes=voipc --fetch-schemes=voipc --service-worker-schemes=voipc --streaming-schemes --mojo-platform-channel-handle=1968 --field-trial-handle=1776,i,11681857538414590341,16903437062759666843,131072 --disable-features=SpareRendererForSitePerProcess,WinRetrieveSuggestionsOnlyOnDemand /prefetch:8 
                            - 2000 - "C:\Users\<USER>\AppData\Local\Programs\3CXDesktopApp\app\3CXDesktopApp.exe" --type=utility --utility-sub-type=network.mojom.NetworkService --lang=en-US --service-sandbox-type=none --ignore-certificate-errors=true --ignore-certificate-errors=true --user-data-dir="C:\Users\<USER>\AppData\Roaming\3CXDesktopApp" --standard-schemes=voipc --enable-sandbox --secure-schemes=voipc --bypasscsp-schemes --cors-schemes=voipc --fetch-schemes=voipc --service-worker-schemes=voipc --streaming-schemes --mojo-platform-channel-handle=2668 --field-trial-handle=1776,i,11681857538414590341,16903437062759666843,131072 --disable-features=SpareRendererForSitePerProcess,WinRetrieveSuggestionsOnlyOnDemand /prefetch:8
                            - 5992 - C:\Windows\system32\reg.exe QUERY HKCU\Software\Microsoft\Windows\CurrentVersion\Run /v 3CXDeskTopApp
                - 5292 - C:\Windows\System32\MsiExec.exe -Embedding 72694A2D400DCC3BBB0B115D94CC57BB
            - 4920 - C:\Windows\System32\svchost.exe -k netsvcs -p
        - 4172 - C:\Windows\Explorer.EXE
        - 2124 - msiexec.exe /i 3CXDesktopApp-18.12.416.msi
        - 1148 - "C:\Windows\System32\msiexec.exe" /i "C:\Users\user\Desktop\3CXDesktopApp-18.12.416.msi"
        - 5632 - C:\Windows\System32\msiexec.exe C:\Windows\system32\msiexec.exe /V
            - 3572 - C:\Windows\SysWOW64\msiexec.exe C:\Windows\syswow64\MsiExec.exe -Embedding CED2B9FCCB3286F624D4E21429967E58
                - 7144 - "C:\Users\user\AppData\Local\Programs\3CXDesktopApp\3CXDesktopApp.exe"
                    - 6824 - "C:\Users\user\AppData\Local\Programs\3CXDesktopApp\app\3CXDesktopApp.exe"
                        - 3316 - "C:\Users\user\AppData\Local\Programs\3CXDesktopApp\app\3CXDesktopApp.exe" --type=gpu-process --user-data-dir="C:\Users\user\AppData\Roaming\3CXDesktopApp" --gpu-preferences=UAAAAAAAAADgAAAYAAAAAAAAAAAAAAAAAABgAAAAAAAwAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAEgAAAAAAAAASAAAAAAAAAAYAAAAAgAAABAAAAAAAAAAGAAAAAAAAAAQAAAAAAAAAAAAAAAOAAAAEAAAAAAAAAABAAAADgAAAAgAAAAAAAAACAAAAAAAAAA= --mojo-platform-channel-handle=1440 --field-trial-handle=1536,i,7618764383340865027,6184991148473069907,131072 --disable-features=SpareRendererForSitePerProcess,WinRetrieveSuggestionsOnlyOnDemand /prefetch:2
            - 6528 - C:\Windows\System32\msiexec.exe C:\Windows\System32\MsiExec.exe -Embedding AFE8E296A8C1D24C8F723B802139FD39
        - 5008 - "C:\Users\user\AppData\Local\Programs\3CXDesktopApp\3CXDesktopApp.exe" autoLaunch
            - 6796 - "C:\Users\user\AppData\Local\Programs\3CXDesktopApp\app\3CXDesktopApp.exe" autoLaunch
                - 6180 - "C:\Users\user\AppData\Local\Programs\3CXDesktopApp\app\3CXDesktopApp.exe" --type=gpu-process --user-data-dir="C:\Users\user\AppData\Roaming\3CXDesktopApp" --gpu-preferences=UAAAAAAAAADgAAAYAAAAAAAAAAAAAAAAAABgAAAAAAAwAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAEgAAAAAAAAASAAAAAAAAAAYAAAAAgAAABAAAAAAAAAAGAAAAAAAAAAQAAAAAAAAAAAAAAAOAAAAEAAAAAAAAAABAAAADgAAAAgAAAAAAAAACAAAAAAAAAA= --mojo-platform-channel-handle=1476 --field-trial-handle=1584,i,18132913741306752357,9231746033290656470,131072 --disable-features=SpareRendererForSitePerProcess,WinRetrieveSuggestionsOnlyOnDemand /prefetch:2
                - 4340 - C:\Windows\System32\reg.exe C:\Windows\system32\reg.exe QUERY HKCU\Software\Microsoft\Windows\CurrentVersion\Run /v 3CXDeskTopApp
                    - 4976 - C:\Windows\System32\conhost.exe C:\Windows\system32\conhost.exe 0xffffffff -ForceV1
        - 3804 - "C:\Users\user\AppData\Local\Programs\3CXDesktopApp\3CXDesktopApp.exe" autoLaunch
            - 6980 - "C:\Users\user\AppData\Local\Programs\3CXDesktopApp\app\3CXDesktopApp.exe" autoLaunch
- https://www.3cx.com/community/threads/3cx-desktop-marked-as-malware-by-sentinelone.123877/
    - The version is 18.10.461, 18.11.1213, each downloaded update msi is also marked.

1. Understanding the scope of the attack and identifying which versions exhibit malicious behavior is crucial for making informed decisions if these compromised versions are present in the organization. How many versions of 3CX running on Windows have been flagged as malware ? 2
2. Determining the age of the malware can help assess the extent of the compromise and track the evolution of malware families and variants. What's the UTC creation time of the .msi malware ? 2023-03-13 06:33:26 UTC
3. Executable files (.exe) are frequently used as primary or secondary malware payloads, while dynamic link libraries (.dll) often load malicious code or enhance malware functionality. Analyzing files deposited by the Microsoft Software Installer (.msi) is crucial for identifying malicious files and investigating their full potential. Which malicious DLLs were dropped by the .msi file ? ffmpeg.dll d3dcompiler_47.dll
4. Recognizing the persistence techniques used in this incident is essential for current mitigation strategies and future defense improvements. What is the MITRE sub-technique ID employed by the .msi files to load the malicious DLL ? T1574.002
5. Recognizing the malware type (threat category) is essential to your investigation, as it can offer valuable insight into the possible malicious actions you'll be examining. What is the malware family of the two malicious DLLs ? trojan
6. As a threat intelligence analyst conducting dynamic analysis, it's vital to understand how malware can evade detection in virtualized environments or analysis systems. This knowledge will help you effectively mitigate or address these evasive tactics. What is the MITRE ID for the virtualization/sandbox evasion techniques used by the two malicious DLLs ? T1497
7. When conducting malware analysis and reverse engineering, understanding anti-analysis techniques is vital to avoid wasting time. Which hypervisor is targeted by the anti-analysis techniques in the ffmpeg.dll file ? VMWare
8. Identifying the cryptographic method used in malware is crucial for understanding the techniques employed to bypass defense mechanisms and execute its functions fully. What encryption algorithm is used by the ffmpeg.dll file ? RC4
9. As an analyst, you've recognized some TTPs involved in the incident, but identifying the APT group responsible will help you search for their usual TTPs and uncover other potential malicious activities. Which group is responsible for this attack ? Lazarus