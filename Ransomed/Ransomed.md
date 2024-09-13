# Ransomed

## Packer

```
┌──(kali㉿kali)-[~/Downloads]
└─$ ProgramExecutableAnalyzer.py challenge.exe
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
Address PE magic bytes    0000003c-00000040    d8000000                                 ....                 PE offset: 216

************************************************************** Rich Headers ***************************************************************
Checksum                  000001a4-000001a8    d8395343                                 .9SC                 1129527768
Calcul checksum           000001a4-000001a8    435339d8                                 CS9.                 Valid checksum
Rich header               00000158-000001a4    009a766f                                 ..vo                 [RES] VS2010 build 30319
Rich header               00000158-000001a4    009d766f                                 ..vo                 [LNK] VS2010 build 30319
Rich header               00000158-000001a4    00937809                                 ..x.                 [IMP] VS2008 SP1 build 30729
Rich header               00000158-000001a4    009e766f                                 ..vo                 [ASM] VS2010 build 30319
Rich header               00000158-000001a4    00ab766f                                 ..vo                 [C++] VS2010 build 30319
Rich header               00000158-000001a4    00aa766f                                 ..vo                 [ C ] VS2010 build 30319
Rich header               00000158-000001a4    00010000                                 ....                 [---] Unmarked objects

*************************************************************** NT Headers ****************************************************************
PE magic bytes            000000d8-000000dc    50450000                                 PE..                 Program Executable magic (PE)

************************************************************** File Headers ***************************************************************
Machine                   000000dc-000000de    4c01                                     L.                   Intel I386/I486/I586
Number of sections        000000de-000000e0    0400                                     ..                   4 sections
DateTimeStamp             000000e0-000000e4    aa10785e                                 ..x^                 Mon Mar 23 02:28:10 2020
Size Optional Header      000000ec-000000ee    e000                                     ..                   Optional headers size: 224
Characteristics           000000ee-000000f0    0201                                     ..                   Image only - can be run
Characteristics           000000ee-000000f0    0201                                     ..                   32 bit word architecture
Characteristics           000000ee-000000f0    0201                                     ..                   No debug informations


************************************************************ Optional Headers *************************************************************
Magic                     000000f0-000000f2    0b01                                     ..                   PE32 magic
MajorVersion              000000f2-000000f3    0a                                       .                    Major linker version: 10
MinorVersion              000000f3-000000f4    00                                       .                    Minor linker version: 0
SizeOfCode                000000f4-000000f8    00b80b00                                 ....                 .text section size: 768000
SizeInitData              000000f8-000000fc    00820900                                 ....                 .data section size: 623104
SizeUnInitData            000000fc-00000100    00000000                                 ....                 .bss section size: 0
AddressEntryPoint         00000100-00000104    10d40900                                 ....                 _start position: 644112
BaseOfCode                00000104-00000108    00100000                                 ....                 .text position: 4096
BaseOfData                00000108-0000010c    00d00b00                                 ....                 .data position: 774144
ImageBase                 0000010c-00000110    00004000                                 ..@.                 Loaded position: (4194304)
SectionAlignment          00000110-00000114    00100000                                 ....                 Section alignment: 4096
FileAlignment             00000114-00000118    00020000                                 ....                 File alignment: 512
MajorOsVersion            00000118-0000011a    0500                                     ..                   Major OS version: 5
MinorOsVersion            0000011a-0000011c    0100                                     ..                   Minor OS version: 1
MajorImageVersion         0000011c-0000011e    0000                                     ..                   Maj Image version: 0
MinorImageVersion         0000011e-00000120    0000                                     ..                   Min Image version: 0
MajorSubsystemVersion     00000120-00000122    0500                                     ..                   Maj SubSystem version: 5
MinorSubsystemVersion     00000122-00000124    0100                                     ..                   Min SubSystem version: 1
Win32VersionValue         00000124-00000128    00000000                                 ....                 Win32 version: 0
SizeOfImage               00000128-0000012c    00b01e00                                 ....                 Image (memory) size: 2011136
SizeOfHeaders             0000012c-00000130    00040000                                 ....                 Headers size: 1024
CheckSum                  00000130-00000134    c2321400                                 .2..                 Checksum: 1323714
Subsystem                 00000134-00000136    0200                                     ..                   Windows GUI subsystem
DllCharacteristics        00000136-00000138    0081                                     ..                   NX compatible
DllCharacteristics        00000136-00000138    0081                                     ..                   Isolation aware
DllCharacteristics        00000136-00000138    0081                                     ..                   Terminal Server aware
SizeOfStackReserve        00000138-0000013c    00002000                                 .. .                 2097152 bytes reserved (stack)
SizeOfStackCommit         0000013c-00000140    00100000                                 ....                 Stack commit size: 4096
SizeOfHeapReserve         00000140-00000144    00002000                                 .. .                 2097152 bytes reserved (heap)
SizeOfHeapCommit          00000148-0000014c    00100000                                 ....                 Heap commit size: 4096

************************************************************ Data Directories *************************************************************
ExportSymbolsTable        00000150-00000158    0000000000000000                         ........             Size: 0 ; RVA: 0
ImportSymbolsTable        00000158-00000160    c4b30b0050000000                         ....P...             Size: 80 ; RVA: 766916
ResourceTable             00000160-00000168    00a0140028810000                         ....(...             Size: 33064 ; RVA: 1351680
ExceptionTable            00000168-00000170    0000000000000000                         ........             Size: 0 ; RVA: 0
CertificateTable          00000170-00000178    0000000000000000                         ........             Size: 0 ; RVA: 0
BaseRelocationTable       00000178-00000180    00301500841a0000                         .0......             Size: 6788 ; RVA: 1388544
DebuggingInformation      00000180-00000188    701300001c000000                         p.......             Size: 28 ; RVA: 4976
ArchitectureData          00000188-00000190    0000000000000000                         ........             Size: 0 ; RVA: 0
GlobalPointerRegister     00000190-00000198    0000000000000000                         ........             Size: 0 ; RVA: 0
ThreadStorageTable        00000198-000001a0    0000000000000000                         ........             Size: 0 ; RVA: 0
LoadConfigurationTable    000001a0-000001a8    20a7000040000000                          ...@...             Size: 64 ; RVA: 42784
BoundImportTable          000001a8-000001b0    0000000000000000                         ........             Size: 0 ; RVA: 0
ImportAddressTable        000001b0-000001b8    0010000018030000                         ........             Size: 792 ; RVA: 4096
DelayImportDescriptor     000001b8-000001c0    0000000000000000                         ........             Size: 0 ; RVA: 0
CLR_Header                000001c0-000001c8    0000000000000000                         ........             Size: 0 ; RVA: 0
Reserved                  000001c8-000001d0    0000000000000000                         ........             Size: 0 ; RVA: 0

**************************************************************** Sections *****************************************************************
Section .text             000001d8-000001dc    74b60b00                                 t...                 Physical address: 767604
Section .text             000001dc-000001e0    00100000                                 ....                 Virtual address: 4096
Section .text             000001e0-000001e4    00b80b00                                 ....                 Size of data: 768000
Section .text             000001e4-000001e8    00040000                                 ....                 Data address: 1024
Section .text             000001f4-000001f8    20000060                                  ..`                 Executable code
Section .text             000001f4-000001f8    20000060                                  ..`                 Executed as code
Section .text             000001f4-000001f8    20000060                                  ..`                 Read permissions
Entry point section       000001f4-000001f8    20000060                                  ..`                 .text
Section .data             00000200-00000204    68cb0800                                 h...                 Physical address: 576360
Section .data             00000204-00000208    00d00b00                                 ....                 Virtual address: 774144
Section .data             00000208-0000020c    00dc0000                                 ....                 Size of data: 56320
Section .data             0000020c-00000210    00bc0b00                                 ....                 Data address: 769024
Section .data             0000021c-00000220    400000c0                                 @...                 Initialized data
Section .data             0000021c-00000220    400000c0                                 @...                 Read permissions
Section .data             0000021c-00000220    400000c0                                 @...                 Write permissions
Section .rsrc             00000228-0000022c    28810000                                 (...                 Physical address: 33064
Section .rsrc             0000022c-00000230    00a01400                                 ....                 Virtual address: 1351680
Section .rsrc             00000230-00000234    00820000                                 ....                 Size of data: 33280
Section .rsrc             00000234-00000238    00980c00                                 ....                 Data address: 825344
Section .rsrc             00000244-00000248    40000040                                 @..@                 Initialized data
Section .rsrc             00000244-00000248    40000040                                 @..@                 Read permissions
Section .reloc            00000250-00000254    00800900                                 ....                 Physical address: 622592
Section .reloc            00000254-00000258    00301500                                 .0..                 Virtual address: 1388544
Section .reloc            00000258-0000025c    00700600                                 .p..                 Size of data: 421888
Section .reloc            0000025c-00000260    001a0d00                                 ....                 Data address: 858624
Section .reloc            0000026c-00000270    40000042                                 @..B                 Initialized data
Section .reloc            0000026c-00000270    40000042                                 @..B                 Discarded as needed
Section .reloc            0000026c-00000270    40000042                                 @..B                 Read permissions

**************************************************************** Resources ****************************************************************
Characteristics           000c9800-000c9804    00000000                                 ....                 0
Timestamp                 000c9804-000c9808    00000000                                 ....                 Thu Jan  1 01:00:00 1970
Major version             000c9808-000c980a    0000                                     ..                   0
Minor version             000c980a-000c980c    0000                                     ..                   0
Entry b'\x96\x040\x80'    000c9810-000c9818    9604008050000080                         ....P...             2147484822
Characteristics           000c9850-000c9854    00000000                                 ....                 0
Timestamp                 000c9854-000c9858    00000000                                 ....                 Thu Jan  1 01:00:00 1970
Major version             000c9858-000c985a    0000                                     ..                   0
Minor version             000c985a-000c985c    0000                                     ..                   0
Entry b'\xc8\x0100'       000c9860-000c9868    c801000068010080                         ....h...             456
Characteristics           000c9968-000c996c    00000000                                 ....                 0
Timestamp                 000c996c-000c9970    00000000                                 ....                 Thu Jan  1 01:00:00 1970
Major version             000c9970-000c9972    0000                                     ..                   0
Minor version             000c9972-000c9974    0000                                     ..                   0
Entry b'e\x0400'          000c9978-000c9980    6504000030030000                         e...0...             1125
Entry Size                000c9b30-000c9b40    e0191500020000000000000000000000         ................     2
Entry b'`\x040\x80'       000c9818-000c9820    6004008070000080                         `...p...             2147484768
Characteristics           000c9870-000c9874    00000000                                 ....                 0
Timestamp                 000c9874-000c9878    00000000                                 ....                 Thu Jan  1 01:00:00 1970
Major version             000c9878-000c987a    0000                                     ..                   0
Minor version             000c987a-000c987c    0000                                     ..                   0
Entry b'\x8b\x0300'       000c9880-000c9888    8b03000098010080                         ........             907
Characteristics           000c9998-000c999c    00000000                                 ....                 0
Timestamp                 000c999c-000c99a0    00000000                                 ....                 Thu Jan  1 01:00:00 1970
Major version             000c99a0-000c99a2    0000                                     ..                   0
Minor version             000c99a2-000c99a4    0000                                     ..                   0
Entry b'\n$00'            000c99a8-000c99b0    0a24000050030000                         .$..P...             9226
Entry Size                000c9b50-000c9b60    080f1500f00600000000000000000000         ................     1776
Entry b'x\x040\x80'       000c9820-000c9828    7804008088000080                         x.......             2147484792
Characteristics           000c9888-000c988c    00000000                                 ....                 0
Timestamp                 000c988c-000c9890    00000000                                 ....                 Thu Jan  1 01:00:00 1970
Major version             000c9890-000c9892    0000                                     ..                   0
Minor version             000c9892-000c9894    0000                                     ..                   0
Entry b'\x90\x0300'       000c9898-000c98a0    90030000b0010080                         ........             912
Characteristics           000c99b0-000c99b4    00000000                                 ....                 0
Timestamp                 000c99b4-000c99b8    00000000                                 ....                 Thu Jan  1 01:00:00 1970
Major version             000c99b8-000c99ba    0000                                     ..                   0
Minor version             000c99ba-000c99bc    0000                                     ..                   0
Entry b'\n$00'            000c99c0-000c99c8    0a24000060030000                         .$..`...             9226
Entry Size                000c9b60-000c9b70    f8151500fa0200000000000000000000         ................     762
Entry Icon                000c9828-000c9830    03000000a0000080                         ........             3
Characteristics           000c98a0-000c98a4    00000000                                 ....                 0
Timestamp                 000c98a4-000c98a8    00000000                                 ....                 Thu Jan  1 01:00:00 1970
Major version             000c98a8-000c98aa    0000                                     ..                   0
Minor version             000c98aa-000c98ac    0000                                     ..                   0
Entry Cursor              000c98b0-000c98b8    01000000c8010080                         ........             1
Characteristics           000c99c8-000c99cc    00000000                                 ....                 0
Timestamp                 000c99cc-000c99d0    00000000                                 ....                 Thu Jan  1 01:00:00 1970
Major version             000c99d0-000c99d2    0000                                     ..                   0
Minor version             000c99d2-000c99d4    0000                                     ..                   0
Entry b'\n$00'            000c99d8-000c99e0    0a24000070030000                         .$..p...             9226
Entry Size                000c9b70-000c9b80    c0a41400a80800000000000000000000         ................     2216
Entry String              000c9830-000c9838    06000000f0000080                         ........             6
Characteristics           000c98f0-000c98f4    00000000                                 ....                 0
Timestamp                 000c98f4-000c98f8    00000000                                 ....                 Thu Jan  1 01:00:00 1970
Major version             000c98f8-000c98fa    0000                                     ..                   0
Minor version             000c98fa-000c98fc    0000                                     ..                   0
Entry b'\x19000'          000c9900-000c9908    1900000088020080                         ........             25
Characteristics           000c9a88-000c9a8c    00000000                                 ....                 0
Timestamp                 000c9a8c-000c9a90    00000000                                 ....                 Thu Jan  1 01:00:00 1970
Major version             000c9a90-000c9a92    0000                                     ..                   0
Minor version             000c9a92-000c9a94    0000                                     ..                   0
Entry b'e\x0400'          000c9a98-000c9aa0    65040000f0030000                         e.......             1125
Entry Size                000c9bf0-000c9c00    f0191500340200000000000000000000         ....4...........     564
Entry Accelerator         000c9838-000c9840    0900000010010080                         ........             9
Characteristics           000c9910-000c9914    00000000                                 ....                 0
Timestamp                 000c9914-000c9918    00000000                                 ....                 Thu Jan  1 01:00:00 1970
Major version             000c9918-000c991a    0000                                     ..                   0
Minor version             000c991a-000c991c    0000                                     ..                   0
Entry b'\xbf000'          000c9920-000c9928    bf000000b8020080                         ........             191
Characteristics           000c9ab8-000c9abc    00000000                                 ....                 0
Timestamp                 000c9abc-000c9ac0    00000000                                 ....                 Thu Jan  1 01:00:00 1970
Major version             000c9ac0-000c9ac2    0000                                     ..                   0
Minor version             000c9ac2-000c9ac4    0000                                     ..                   0
Entry b'e\x0400'          000c9ac8-000c9ad0    6504000010040000                         e.......             1125
Entry Size                000c9c10-000c9c20    58191500780000000000000000000000         X...x...........     120
Entry Group Icon          000c9840-000c9848    0e00000030010080                         ....0...             14
Characteristics           000c9930-000c9934    00000000                                 ....                 0
Timestamp                 000c9934-000c9938    00000000                                 ....                 Thu Jan  1 01:00:00 1970
Major version             000c9938-000c993a    0000                                     ..                   0
Minor version             000c993a-000c993c    0000                                     ..                   0
Entry b'}000'             000c9940-000c9948    7d000000e8020080                         }.......             125
Characteristics           000c9ae8-000c9aec    00000000                                 ....                 0
Timestamp                 000c9aec-000c9af0    00000000                                 ....                 Thu Jan  1 01:00:00 1970
Major version             000c9af0-000c9af2    0000                                     ..                   0
Minor version             000c9af2-000c9af4    0000                                     ..                   0
Entry b'\n$00'            000c9af8-000c9b00    0a24000030040000                         .$..0...             9226
Entry Size                000c9c30-000c9c40    e00e1500220000000000000000000000         ...."...........     34
Entry b'\xf1000'          000c9848-000c9850    f100000050010080                         ....P...             241
Characteristics           000c9950-000c9954    00000000                                 ....                 0
Timestamp                 000c9954-000c9958    00000000                                 ....                 Thu Jan  1 01:00:00 1970
Major version             000c9958-000c995a    0000                                     ..                   0
Minor version             000c995a-000c995c    0000                                     ..                   0
Entry b'\xb5\x0100'       000c9960-000c9968    b501000018030080                         ........             437
Characteristics           000c9b18-000c9b1c    00000000                                 ....                 0
Timestamp                 000c9b1c-000c9b20    00000000                                 ....                 Thu Jan  1 01:00:00 1970
Major version             000c9b20-000c9b22    0000                                     ..                   0
Minor version             000c9b22-000c9b24    0000                                     ..                   0
Entry b'e\x0400'          000c9b28-000c9b30    6504000050040000                         e...P...             1125
Entry Size                000c9c50-000c9c60    d01915000a0000000000000000000000         ................     10

*********************************************************** Functions imported ************************************************************
DateTimeStamp             000ba7c8-000ba7cc    00000000                                 ....                 Thu Jan  1 01:00:00 1970
Name                      000bb6d8-000bb6e4    4b45524e454c33322e646c6c                 KERNEL32.dll
Function name             000bab56-000bab67    5465726d696e61746550726f63657373         TerminateProcess
Function name             000bab6a-000bab7d    47657445786974436f646550726f63657373     GetExitCodeProcess
Function name             000bab80-000bab8e    47657456657273696f6e457841               GetVersionExA
Function name             000bab90-000baba3    56657269667956657273696f6e496e666f41     VerifyVersionInfoA
Function name             000baba6-000babb2    436f707946696c65457841                   CopyFileExA
Function name             000babb4-000babc3    476574436f6e736f6c654d6f6465             GetConsoleMode
Function name             000babc6-000babd3    476574436f6e736f6c654350                 GetConsoleCP
Function name             000babd6-000babe7    5665724c616e67756167654e616d6541         VerLanguageNameA
Function name             000babea-000babf8    47657444726976655479706557               GetDriveTypeW
Function name             000babfa-000bac17    FindFirstChangeNotificationW
Function name             000bac1a-000bac32    FreeEnvironmentStringsW
Function name             000bac34-000bac49    5265717565737457616b6575704c6174656e6379 RequestWakeupLatency
Function name             000bac4c-000bac61    536574566f6c756d654d6f756e74506f696e7441 SetVolumeMountPointA
Function name             000bac64-000bac75    4765744c6f6e67506174684e616d6541         GetLongPathNameA
Function name             000bac78-000bac82    436f707946696c6557                       CopyFileW
Function name             000bac84-000bac90    546c7347657456616c7565                   TlsGetValue
Function name             000bac92-000baca7    476574436f6e736f6c65437572736f72496e666f GetConsoleCursorInfo
Function name             000bacaa-000bacb6    4c6f63616c48616e646c65                   LocalHandle
Function name             000bacb8-000bacd8    SystemTimeToTzSpecificLocalTime
Function name             000bacda-000bacf7    GetProcessShutdownParameters
Function name             000bacfa-000bad0e    4d756c746942797465546f5769646543686172   MultiByteToWideChar
Function name             000bad10-000bad1c    4c6f63616c556e6c6f636b                   LocalUnlock
Function name             000bad1e-000bad37    GetNamedPipeHandleStateW
Function name             000bad3a-000bad53    BuildCommDCBAndTimeoutsW
Function name             000bad56-000bad65    47657450726f6341646472657373             GetProcAddress
Function name             000bad68-000bad79    4765744d6f64756c6548616e646c6541         GetModuleHandleA
Function name             000bad7c-000bad88    476c6f62616c416c6c6f63                   GlobalAlloc
Function name             000bad8a-000bad90    536c656570                               Sleep
Function name             000bad92-000bad9c    4d6f766546696c6541                       MoveFileA
Function name             000bad9e-000badae    476574436f6d6d616e644c696e6557           GetCommandLineW
Function name             000badb0-000badc5    496e7465726c6f636b656444656372656d656e74 InterlockedDecrement
Function name             000badc8-000badd4    44656c65746546696c6557                   DeleteFileW
Function name             000badd6-000badf7    GetVolumePathNamesForVolumeNameW
Function name             000badfa-000bae13    GetPrivateProfileStringA
Function name             000bae16-000bae2c    GetPrivateProfileIntA
Function name             000bae2e-000bae37    4865617053697a65                         HeapSize
Function name             000bae3a-000bae4a    47657450726f636573734865617073           GetProcessHeaps
Function name             000bae4c-000bae5d    4372656174654e616d65645069706541         CreateNamedPipeA
Function name             000bae60-000bae72    53657446696c6553686f72744e616d6557       SetFileShortNameW
Function name             000bae74-000bae84    47657453746172747570496e666f57           GetStartupInfoW
Function name             000bae86-000bae9e    GetEnvironmentVariableA
Function name             000baea0-000baead    4765744350496e666f457841                 GetCPInfoExA
Function name             000baeb0-000baec5    47657457696e646f77734469726563746f727941 GetWindowsDirectoryA
Function name             000baec8-000baee1    GetSystemWow64DirectoryA
Function name             000baee4-000baef1    4765744c6173744572726f72                 GetLastError
Function name             000baef4-000baf09    577269746550726f66696c6553656374696f6e57 WriteProfileSectionW
Function name             000baf0c-000baf1d    47657443616c656e646172496e666f41         GetCalendarInfoA
Function name             000baf20-000baf2d    5365744c6173744572726f72                 SetLastError
Function name             000baf30-000baf42    47657445786974436f6465546872656164       GetExitCodeThread
Function name             000baf44-000baf56    57616974466f7244656275674576656e74       WaitForDebugEvent
Function name             000baf58-000baf67    46696e64466972737446696c6541             FindFirstFileA
Function name             000baf6a-000baf7a    5265616446696c6553636174746572           ReadFileScatter
Function name             000baf7c-000baf85    5265616446696c65                         ReadFile
Function name             000baf88-000baf9e    SetDefaultCommConfigA
Function name             000bafa0-000bafbf    GetNumberOfConsoleMouseButtons
Function name             000bafc2-000bafcd    476c6f62616c57697265                     GlobalWire
Function name             000bafd0-000bafec    WritePrivateProfileSectionW
Function name             000bafee-000bb002    577269746550726f66696c65537472696e6741   WriteProfileStringA
Function name             000bb004-000bb00d    6c73747263617457                         lstrcatW
Function name             000bb010-000bb02c    FindCloseChangeNotification
Function name             000bb02e-000bb03c    43726561746541637443747841               CreateActCtxA
Function name             000bb03e-000bb057    InterlockedPopEntrySList
Function name             000bb05a-000bb06d    4f75747075744465627567537472696e6757     OutputDebugStringW
Function name             000bb070-000bb084    496e7465726c6f636b656445786368616e6765   InterlockedExchange
Function name             000bb086-000bb097    536574436f6e736f6c655469746c6557         SetConsoleTitleW
Function name             000bb09a-000bb0ab    446566696e65446f7344657669636557         DefineDosDeviceW
Function name             000bb0ae-000bb0bb    4c6f61644c69627261727957                 LoadLibraryW
Function name             000bb0be-000bb0d9    WritePrivateProfileStringW
Function name             000bb0dc-000bb0eb    576169744e616d65645069706557             WaitNamedPipeW
Function name             000bb0ee-000bb0fd    536574436f6e736f6c654d6f6465             SetConsoleMode
Function name             000bb100-000bb113    48656170536574496e666f726d6174696f6e     HeapSetInformation
Function name             000bb116-000bb125    556e726567697374657257616974             UnregisterWait
Function name             000bb128-000bb13a    5065656b436f6e736f6c65496e70757441       PeekConsoleInputA
Function name             000bab42-000bab53    46696e644669727374566f6c756d6557         FindFirstVolumeW
Function name             000bb150-000bb15c    44656c65746546696c6541                   DeleteFileA
Function name             000bb15e-000bb169    4c6f61644d6f64756c65                     LoadModule
Function name             000bb16c-000bb18b    GetPrivateProfileSectionNamesW
Function name             000bb18e-000bb19f    456e756d54696d65466f726d61747341         EnumTimeFormatsA
Function name             000bb1a2-000bb1af    5365744c6f63616c54696d65                 SetLocalTime
Function name             000bb1b2-000bb1c0    46696e644e65787446696c6541               FindNextFileA
Function name             000bb1c2-000bb1d1    46696e64466972737446696c6557             FindFirstFileW
Function name             000bb1d4-000bb1ec    FreeEnvironmentStringsA
Function name             000bb1ee-000bb1ff    43726561746553656d6170686f726557         CreateSemaphoreW
Function name             000bb202-000bb215    4f75747075744465627567537472696e6741     OutputDebugStringA
Function name             000bb218-000bb221    6c73747263707957                         lstrcpyW
Function name             000bb224-000bb22d    4865617057616c6b                         HeapWalk
Function name             000bb230-000bb240    437265617465486172644c696e6b57           CreateHardLinkW
Function name             000bb242-000bb251    5261697365457863657074696f6e             RaiseException
Function name             000bb254-000bb262    47657453797374656d54696d65               GetSystemTime
Function name             000bb264-000bb26f    556e6c6f636b46696c65                     UnlockFile
Function name             000bb272-000bb286    456e756d43616c656e646172496e666f457841   EnumCalendarInfoExA
Function name             000bb288-000bb294    4d6f766546696c65457841                   MoveFileExA
Function name             000bb296-000bb2b7    GetVolumePathNamesForVolumeNameA
Function name             000bb2ba-000bb2d5    SetConsoleScreenBufferSize
Function name             000bb2d8-000bb2e4    5365617263685061746857                   SearchPathW
Function name             000bb2e6-000bb2f6    4973426164537472696e6750747257           IsBadStringPtrW
Function name             000bb2f8-000bb305    47657441746f6d4e616d6557                 GetAtomNameW
Function name             000bb308-000bb323    GetConsoleAliasExesLengthA
Function name             000bb326-000bb339    5772697465436f6e736f6c65496e70757441     WriteConsoleInputA
Function name             000bb33c-000bb346    4c6f63616c4c6f636b                       LocalLock
Function name             000bb348-000bb355    536574436f6d6d5374617465                 SetCommState
Function name             000bb358-000bb36b    456e756d53797374656d4c6f63616c657341     EnumSystemLocalesA
Function name             000bb36e-000bb387    GetNumaHighestNodeNumber
Function name             000bb38a-000bb397    536574456e644f6646696c65                 SetEndOfFile
Function name             000bb39a-000bb3aa    526573657457726974655761746368           ResetWriteWatch
Function name             000bb3ac-000bb3c8    SetUnhandledExceptionFilter
Function name             000bb3ca-000bb3d9    4f70656e53656d6170686f726541             OpenSemaphoreA
Function name             000bb3dc-000bb3f8    GetLargestConsoleWindowSize
Function name             000bb3fa-000bb40c    47657450726f66696c65537472696e6741       GetProfileStringA
Function name             000bb40e-000bb41c    5a6f6d62696679416374437478               ZombifyActCtx
Function name             000bb41e-000bb42f    456e756d44617465466f726d61747357         EnumDateFormatsW
Function name             000bb432-000bb44a    SetSystemTimeAdjustment
Function name             000bb44c-000bb457    4f70656e4d7574657857                     OpenMutexW
Function name             000bb45a-000bb46b    476574436f6d70757465724e616d6541         GetComputerNameA
Function name             000bb46e-000bb47a    48656170436f6d70616374                   HeapCompact
Function name             000bb47c-000bb48e    436f6d6d436f6e6669674469616c6f6741       CommConfigDialogA
Function name             000bb490-000bb49b    4f70656e4d7574657841                     OpenMutexA
Function name             000bb49e-000bb4ad    476574537472696e675479706541             GetStringTypeA
Function name             000bb4b0-000bb4c4    53657453797374656d506f7765725374617465   SetSystemPowerState
Function name             000bb4c6-000bb4d4    46696e645265736f7572636541               FindResourceA
Function name             000bb4d6-000bb4ec    DeleteTimerQueueTimer
Function name             000bb4ee-000bb501    456e756d5265736f757263654e616d657357     EnumResourceNamesW
Function name             000bb504-000bb51a    CreateTimerQueueTimer
Function name             000bb51c-000bb52c    47657450726f6365737354696d6573           GetProcessTimes
Function name             000bb52e-000bb54a    RegisterWaitForSingleObject
Function name             000bb54c-000bb559    497342616452656164507472                 IsBadReadPtr
Function name             000bb55c-000bb570    47657443757272656e7450726f636573734964   GetCurrentProcessId
Function name             000bb572-000bb580    466174616c4170704578697457               FatalAppExitW
Function name             000bb582-000bb595    47657446696c654174747269627574657357     GetFileAttributesW
Function name             000bb598-000bb5a2    6c7374726370796e57                       lstrcpynW
Function name             000bb5a4-000bb5b8    446973636f6e6e6563744e616d656450697065   DisconnectNamedPipe
Function name             000bb5ba-000bb5d6    FillConsoleOutputCharacterA
Function name             000bb5d8-000bb5ef    GetCompressedFileSizeA
Function name             000bb5f2-000bb603    47657446756c6c506174684e616d6541         GetFullPathNameA
Function name             000bb606-000bb61a    577269746550726f66696c65537472696e6757   WriteProfileStringW
Function name             000bb61c-000bb634    SetInformationJobObject
Function name             000bb636-000bb645    476c6f62616c41646441746f6d41             GlobalAddAtomA
Function name             000bb648-000bb659    456e756d44617465466f726d61747341         EnumDateFormatsA
Function name             000bb65c-000bb66f    5465726d696e6174654a6f624f626a656374     TerminateJobObject
Function name             000bb672-000bb682    5175657279446f7344657669636557           QueryDosDeviceW
Function name             000bb684-000bb699    4c65617665437269746963616c53656374696f6e LeaveCriticalSection
Function name             000bb69c-000bb6b1    53657443757272656e744469726563746f727941 SetCurrentDirectoryA
Function name             000bb6b4-000bb6c6    53657446696c6553686f72744e616d6541       SetFileShortNameA
Function name             000bb6c8-000bb6d7    47657442696e6172795479706557             GetBinaryTypeW
Function name             000bba5a-000bba66    436c6f736548616e646c65                   CloseHandle
Function name             000bb13c-000bb14d    4765744e756d626572466f726d617441         GetNumberFormatA
Function name             000bab2e-000bab3f    4f70656e46696c654d617070696e6741         OpenFileMappingA
Function name             000bb72e-000bb73c    456e636f6465506f696e746572               EncodePointer
Function name             000bb73e-000bb74c    4465636f6465506f696e746572               DecodePointer
Function name             000bb74e-000bb768    IsProcessorFeaturePresent
Function name             000bb76a-000bb773    546c73416c6c6f63                         TlsAlloc
Function name             000bb776-000bb782    546c7353657456616c7565                   TlsSetValue
Function name             000bb784-000bb797    47657443757272656e745468726561644964     GetCurrentThreadId
Function name             000bb79a-000bb7a2    546c7346726565                           TlsFree
Function name             000bb7a4-000bb7b5    4765744d6f64756c6548616e646c6557         GetModuleHandleW
Function name             000bb7b8-000bb7cd    496e7465726c6f636b6564496e6372656d656e74 InterlockedIncrement
Function name             000bb7d0-000bb7dc    4578697450726f63657373                   ExitProcess
Function name             000bb7de-000bb7eb    4865617056616c6964617465                 HeapValidate
Function name             000bb7ee-000bb803    456e746572437269746963616c53656374696f6e EnterCriticalSection
Function name             000bb806-000bb815    53657448616e646c65436f756e74             SetHandleCount
Function name             000bb818-000bb825    47657453746448616e646c65                 GetStdHandle
Function name             000bb828-000bb84e    InitializeCriticalSectionAndSpinCount
Function name             000bb850-000bb85c    47657446696c6554797065                   GetFileType
Function name             000bb85e-000bb874    DeleteCriticalSection
Function name             000bb876-000bb888    47657443757272656e7450726f63657373       GetCurrentProcess
Function name             000bb88a-000bb8a3    UnhandledExceptionFilter
Function name             000bb8a6-000bb8b8    4973446562756767657250726573656e74       IsDebuggerPresent
Function name             000bb8ba-000bb8cd    4765744d6f64756c6546696c654e616d6557     GetModuleFileNameW
Function name             000bb8d0-000bb8e8    QueryPerformanceCounter
Function name             000bb8ea-000bb8f7    4765745469636b436f756e74                 GetTickCount
Function name             000bb8fa-000bb912    GetSystemTimeAsFileTime
Function name             000bb914-000bb92b    GetEnvironmentStringsW
Function name             000bb92e-000bb939    48656170437265617465                     HeapCreate
Function name             000bb93c-000bb946    577269746546696c65                       WriteFile
Function name             000bb948-000bb94f    476574414350                             GetACP
Function name             000bb952-000bb95b    4765744f454d4350                         GetOEMCP
Function name             000bb95e-000bb968    4765744350496e666f                       GetCPInfo
Function name             000bb96a-000bb97a    497356616c6964436f646550616765           IsValidCodePage
Function name             000bb97c-000bb986    52746c556e77696e64                       RtlUnwind
Function name             000bb988-000bb992    48656170416c6c6f63                       HeapAlloc
Function name             000bb994-000bb9a7    4765744d6f64756c6546696c654e616d6541     GetModuleFileNameA
Function name             000bb9aa-000bb9b6    486561705265416c6c6f63                   HeapReAlloc
Function name             000bb9b8-000bb9cd    486561705175657279496e666f726d6174696f6e HeapQueryInformation
Function name             000bb9d0-000bb9d9    4865617046726565                         HeapFree
Function name             000bb9dc-000bb9eb    53657446696c65506f696e746572             SetFilePointer
Function name             000bb9ee-000bba02    5769646543686172546f4d756c746942797465   WideCharToMultiByte
Function name             000bba04-000bba12    5772697465436f6e736f6c6557               WriteConsoleW
Function name             000bba14-000bba21    4c434d6170537472696e6757                 LCMapStringW
Function name             000bba24-000bba33    476574537472696e675479706557             GetStringTypeW
Function name             000bba36-000bba47    466c75736846696c6542756666657273         FlushFileBuffers
Function name             000bba4a-000bba57    53657453746448616e646c65                 SetStdHandle
Function name             000bba68-000bba74    43726561746546696c6557                   CreateFileW
DateTimeStamp             000ba7dc-000ba7e0    00000000                                 ....                 Thu Jan  1 01:00:00 1970
Name                      000bb706-000bb710    5553455233322e646c6c                     USER32.dll
Function name             000bb6e8-000bb6f6    4765744d656e754974656d4944               GetMenuItemID
Function name             000bb6f8-000bb706    476574437572736f72496e666f               GetCursorInfo
DateTimeStamp             000ba7f0-000ba7f4    00000000                                 ....                 Thu Jan  1 01:00:00 1970
Name                      000bb722-000bb72b    47444933322e646c6c                       GDI32.dll
Function name             000bb714-000bb722    4765744269746d617042697473               GetBitmapBits
DateTimeStamp             000ba804-000ba808    00000000                                 ....                 Thu Jan  1 01:00:00 1970

┌──(kali㉿kali)-[~/Downloads]
└─$ EntropyAnalysis --all-characters challenge.exe

EntropyAnalysis  Copyright (C) 2023, 2024  Maurice Lambert
This program comes with ABSOLUTELY NO WARRANTY.
This is free software, and you are welcome to redistribute it
under certain conditions.
'challenge.exe' full file entropy analysis:
000000000000-000000138a00    7.677197645052777
┌──(pyr2)─(kali㉿kali)-[~/Downloads]
└─$ speakeasy -t challenge.exe -d dmp
* exec: module_entry
0x49d4d7: 'kernel32.VirtualProtect(0x5bb000, 0x30000, 0x40, 0x1211fc4)' -> 0x1
0x5c1236: 'kernel32.GetLastError()' -> 0x0
0x5c1265: 'kernel32.GetLocaleInfoA("LOCALE_USER_DEFAULT", 0x3, 0x12119dc, 0x10c)' -> 0x0
0x5c1236: 'kernel32.GetLastError()' -> 0x0
0x5c1265: 'kernel32.GetLocaleInfoA("LOCALE_USER_DEFAULT", 0x3, 0x12119dc, 0x10c)' -> 0x0
0x5c1236: 'kernel32.GetLastError()' -> 0x0
0x5c1265: 'kernel32.GetLocaleInfoA("LOCALE_USER_DEFAULT", 0x3, 0x12119dc, 0x10c)' -> 0x0
0x5c1236: 'kernel32.GetLastError()' -> 0x0
0x5c1265: 'kernel32.GetLocaleInfoA("LOCALE_USER_DEFAULT", 0x3, 0x12119dc, 0x10c)' -> 0x0
0x5c1236: 'kernel32.GetLastError()' -> 0x0
0x5c1265: 'kernel32.GetLocaleInfoA("LOCALE_USER_DEFAULT", 0x3, 0x12119dc, 0x10c)' -> 0x0
0x5c1236: 'kernel32.GetLastError()' -> 0x0
0x5c1265: 'kernel32.GetLocaleInfoA("LOCALE_USER_DEFAULT", 0x3, 0x12119dc, 0x10c)' -> 0x0
0x5c1236: 'kernel32.GetLastError()' -> 0x0
0x5c1265: 'kernel32.GetLocaleInfoA("LOCALE_USER_DEFAULT", 0x3, 0x12119dc, 0x10c)' -> 0x0
0x5c1236: 'kernel32.GetLastError()' -> 0x0
0x5c1265: 'kernel32.GetLocaleInfoA("LOCALE_USER_DEFAULT", 0x3, 0x12119dc, 0x10c)' -> 0x0
0x5c1236: 'kernel32.GetLastError()' -> 0x0
0x5c1265: 'kernel32.GetLocaleInfoA("LOCALE_USER_DEFAULT", 0x3, 0x12119dc, 0x10c)' -> 0x0
0x5c1236: 'kernel32.GetLastError()' -> 0x0
0x5c1265: 'kernel32.GetLocaleInfoA("LOCALE_USER_DEFAULT", 0x3, 0x12119dc, 0x10c)' -> 0x0
0x5c1236: 'kernel32.GetLastError()' -> 0x0
0x5c1265: 'kernel32.GetLocaleInfoA("LOCALE_USER_DEFAULT", 0x3, 0x12119dc, 0x10c)' -> 0x0
0x5c1236: 'kernel32.GetLastError()' -> 0x0
0x5c1265: 'kernel32.GetLocaleInfoA("LOCALE_USER_DEFAULT", 0x3, 0x12119dc, 0x10c)' -> 0x0
0x5c1236: 'kernel32.GetLastError()' -> 0x0
0x5c1265: 'kernel32.GetLocaleInfoA("LOCALE_USER_DEFAULT", 0x3, 0x12119dc, 0x10c)' -> 0x0
0x5c1236: 'kernel32.GetLastError()' -> 0x0
0x5c1265: 'kernel32.GetLocaleInfoA("LOCALE_USER_DEFAULT", 0x3, 0x12119dc, 0x10c)' -> 0x0
0x5c1236: 'kernel32.GetLastError()' -> 0x0
0x5c1265: 'kernel32.GetLocaleInfoA("LOCALE_USER_DEFAULT", 0x3, 0x12119dc, 0x10c)' -> 0x0
0x5c1236: 'kernel32.GetLastError()' -> 0x0
0x5c1265: 'kernel32.GetLocaleInfoA("LOCALE_USER_DEFAULT", 0x3, 0x12119dc, 0x10c)' -> 0x0
0x5c1236: 'kernel32.GetLastError()' -> 0x0
0x5c1265: 'kernel32.GetLocaleInfoA("LOCALE_USER_DEFAULT", 0x3, 0x12119dc, 0x10c)' -> 0x0
0x5c1236: 'kernel32.GetLastError()' -> 0x0
0x5c1265: 'kernel32.GetLocaleInfoA("LOCALE_USER_DEFAULT", 0x3, 0x12119dc, 0x10c)' -> 0x0
0x5c1236: 'kernel32.GetLastError()' -> 0x0
0x5c1265: 'kernel32.GetLocaleInfoA("LOCALE_USER_DEFAULT", 0x3, 0x12119dc, 0x10c)' -> 0x0
0x5c1236: 'kernel32.GetLastError()' -> 0x0
0x5c1265: 'kernel32.GetLocaleInfoA("LOCALE_USER_DEFAULT", 0x3, 0x12119dc, 0x10c)' -> 0x0
0x5c7ad5: 'kernel32.GetTickCount()' -> 0x5265c14
0x5d4770: 'kernel32.GetTickCount()' -> 0x5265c28
0x5d477b: 'kernel32.GetTickCount()' -> 0x5265c3c
0x5d4770: 'kernel32.GetTickCount()' -> 0x5265c50
0x5d477b: 'kernel32.GetTickCount()' -> 0x5265c64
0x5d4770: 'kernel32.GetTickCount()' -> 0x5265c78
0x5d477b: 'kernel32.GetTickCount()' -> 0x5265c8c
0x5d4770: 'kernel32.GetTickCount()' -> 0x5265ca0
0x5d477b: 'kernel32.GetTickCount()' -> 0x5265cb4
0x5d4770: 'kernel32.GetTickCount()' -> 0x5265cc8
0x5d477b: 'kernel32.GetTickCount()' -> 0x5265cdc
* Child process timeout reached after 60 seconds
* Timeout of 60 sec(s) reached.
* Saving memory dump archive to dmp
* Finished emulating

┌──(pyr2)─(kali㉿kali)-[~/Downloads]
└─$ strings -9 emu.module.challenge.0x400000.mem
!This program cannot be run in DOS mode.
wugehecujijiyigawiniban
harewiniritefizicojohunizufadero
jasenizihowicefohayuzesemanehuxi
Cuvoke noteyefuhepiko
nasecolokig
xotemopefobenokikohepecehojeniloparejevozisidozesiyagaxumosulenak
Yutuviya xexurohev
Sewonesayeyijaj medujecurodop
Napotage kivocakeh vupi yujugu yayo
suzahizanuwaronaxolugupet
mivufuhasekineyemawunadudujoxeridefenesu
kuxebowahukafiganazixosalumoxudato
yulinamukogibijuridorevotiwudadasemezabeme
Dofikicoyogeyay jorilipu sivic piyibekepupez heronujoceyar
Zuya babetaroj
Werawoko modi vatuju
Zuvaxucefijahi
Totalive noviyalogi
Fuvavajojefow gur reb
cusaxuvucetijuhipamihamivadadamiy
f:\dd\vctools\crt_bld\self_x86\crt\src\onexit.c
f:\dd\vctools\crt_bld\self_x86\crt\src\tidtable.c
FlsSetValue
FlsGetValue
CorExitProcess
Error: memory allocation: bad memory block type.
Invalid allocation size: %Iu bytes.
Client hook allocation failure.
Client hook allocation failure at file %hs line %d.
Error: possible heap corruption at or near 0x%p
The Block at 0x%p was allocated by aligned routines, use _aligned_realloc()
Error: memory allocation: bad memory block type.
Memory allocated at %hs(%d).
Invalid allocation size: %Iu bytes.
Memory allocated at %hs(%d).
Client hook re-allocation failure.
Client hook re-allocation failure at file %hs line %d.
HEAP CORRUPTION DETECTED: after %hs block (#%d) at 0x%p.
CRT detected that the application wrote to memory after end of heap buffer.
HEAP CORRUPTION DETECTED: after %hs block (#%d) at 0x%p.
CRT detected that the application wrote to memory after end of heap buffer.
Memory allocated at %hs(%d).
HEAP CORRUPTION DETECTED: before %hs block (#%d) at 0x%p.
CRT detected that the application wrote to memory before start of heap buffer.
HEAP CORRUPTION DETECTED: before %hs block (#%d) at 0x%p.
CRT detected that the application wrote to memory before start of heap buffer.
Memory allocated at %hs(%d).
Client hook free failure.
The Block at 0x%p was allocated by aligned routines, use _aligned_free()
%hs located at 0x%p is %Iu bytes long.
%hs located at 0x%p is %Iu bytes long.
Memory allocated at %hs(%d).
HEAP CORRUPTION DETECTED: on top of Free block at 0x%p.
CRT detected that the application wrote to a heap buffer that was freed.
HEAP CORRUPTION DETECTED: on top of Free block at 0x%p.
CRT detected that the application wrote to a heap buffer that was freed.
Memory allocated at %hs(%d).
_heapchk fails with unknown return value!
_heapchk fails with _HEAPBADPTR.
_heapchk fails with _HEAPBADEND.
_heapchk fails with _HEAPBADNODE.
_heapchk fails with _HEAPBADBEGIN.
Bad memory block found at 0x%p.
Bad memory block found at 0x%p.
Memory allocated at %hs(%d).
Object dump complete.
crt block at 0x%p, subtype %x, %Iu bytes long.
normal block at 0x%p, %Iu bytes long.
client block at 0x%p, subtype %x, %Iu bytes long.
%hs(%d) :
#File Error#(%d) :
Dumping objects ->
 Data: <%s> %s
Detected memory leaks!
f:\dd\vctools\crt_bld\self_x86\crt\src\_file.c
f:\dd\vctools\crt_bld\self_x86\crt\src\_sftbuf.c
f:\dd\vctools\crt_bld\self_x86\crt\src\ioinit.c
f:\dd\vctools\crt_bld\self_x86\crt\src\stdenvp.c
f:\dd\vctools\crt_bld\self_x86\crt\src\stdargv.c
f:\dd\vctools\crt_bld\self_x86\crt\src\w_env.c
f:\dd\vctools\crt_bld\self_x86\crt\src\mbctype.c
dddd, MMMM dd, yyyy
September
Wednesday
_nextafter
f:\dd\vctools\crt_bld\self_x86\crt\src\mlock.c
Assertion Failed
Microsoft Visual C++ Debug Library
_CrtDbgReport: String too long or IO Error
Debug %s!
Program: %s%s%s%s%s%s%s%s%s%s%s%s
(Press Retry to debug the application)
Expression:
For information on how your program can cause an assertion
failure, see the Visual C++ documentation on asserts.
<program name unknown>
f:\dd\vctools\crt_bld\self_x86\crt\src\_getbuf.c
%s(%d) : %s
Assertion failed!
Assertion failed:
<file unknown>
Second Chance Assertion Failed: File
_CrtDbgReport: String too long or Invalid characters in String
GetProcessWindowStation
GetUserObjectInformationW
GetLastActivePopup
GetActiveWindow
MessageBoxW
 !"#$%&'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\]^_`abcdefghijklmnopqrstuvwxyz{|}~
 !"#$%&'()*+,-./0123456789:;<=>?@abcdefghijklmnopqrstuvwxyz[\]^_`abcdefghijklmnopqrstuvwxyz{|}~
 !"#$%&'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\]^_`ABCDEFGHIJKLMNOPQRSTUVWXYZ{|}~
GetUserObjectInformationA
MessageBoxA
f:\dd\vctools\crt_bld\self_x86\crt\src\output.c
bad exception
Unknown exception
 Complete Object Locator'
 Class Hierarchy Descriptor'
 Base Class Array'
 Base Class Descriptor at (
 Type Descriptor'
`local static thread guard'
`managed vector copy constructor iterator'
`vector vbase copy constructor iterator'
`vector copy constructor iterator'
`dynamic atexit destructor for '
`dynamic initializer for '
`eh vector vbase copy constructor iterator'
`eh vector copy constructor iterator'
`managed vector destructor iterator'
`managed vector constructor iterator'
`placement delete[] closure'
`placement delete closure'
`omni callsig'
 delete[]
`local vftable constructor closure'
`local vftable'
`udt returning'
`copy constructor closure'
`eh vector vbase constructor iterator'
`eh vector destructor iterator'
`eh vector constructor iterator'
`virtual displacement map'
`vector vbase constructor iterator'
`vector destructor iterator'
`vector constructor iterator'
`scalar deleting destructor'
`default constructor closure'
`vector deleting destructor'
`vbase destructor'
`local static guard'
`vbtable'
`vftable'
__unaligned
__restrict
__clrcall
__fastcall
__thiscall
__stdcall
C:\moz\vidaj.pdb
alarW_dRo
qP.j]LU>Y
0jnZ=<::SK
m6YiFq_3r
jWlsuybM*h
t%WD`a$-{
z&F+G[PjMq
4r(>z'R|5
t\{\yjivc
.FGET<Z!(
=}>b[wo O
wfiGdwd6Gv"
K\jF8GzF,
@s(     P=CWs
I[ck{T/}1
$GKL0V6cX
I3s*vy#Dv
*{o fpoG-
"''%$"kpulF
01}N#nQ<wY
ZPkhJE?($xo
lV|UB-"bA7
^#zW_{hN_
l?KP9,H%W4Q
L[C^p-*(p
L}#;wiF^W
w|Q-=JT#T
7bh!:ih>3
p/}3B)[<&
nGm     ]&R&G
Q+/O7Jz7u-
 D\.WM06)
tS8#TRS AYv}
:Ei^J/qQkl2f
T_%=x~1q#
1v&gY;1/Ud
+F.jf/H:wh%
&UMKxkJ>n
9YS'a(8]T
S?&$!&>}jm.
HD1Me{}_]
cXBgPd<y%
zk$H<9xo!!
{xqA:6!\%
wB'f?nq'6
LoY&21iG_2_
Pt9Dp/V<F
OpenFileMappingA
FindFirstVolumeW
TerminateProcess
GetExitCodeProcess
GetVersionExA
VerifyVersionInfoA
CopyFileExA
GetConsoleMode
GetConsoleCP
VerLanguageNameA
GetDriveTypeW
FindFirstChangeNotificationW
FreeEnvironmentStringsW
RequestWakeupLatency
SetVolumeMountPointA
GetLongPathNameA
CopyFileW
TlsGetValue
GetConsoleCursorInfo
LocalHandle
SystemTimeToTzSpecificLocalTime
GetProcessShutdownParameters
MultiByteToWideChar
LocalUnlock
GetNamedPipeHandleStateW
BuildCommDCBAndTimeoutsW
GetProcAddress
GetModuleHandleA
GlobalAlloc
MoveFileA
GetCommandLineW
InterlockedDecrement
DeleteFileW
GetVolumePathNamesForVolumeNameW
GetPrivateProfileStringA
GetPrivateProfileIntA
GetProcessHeaps
CreateNamedPipeA
SetFileShortNameW
GetStartupInfoW
GetEnvironmentVariableA
GetCPInfoExA
GetWindowsDirectoryA
GetSystemWow64DirectoryA
GetLastError
WriteProfileSectionW
GetCalendarInfoA
SetLastError
GetExitCodeThread
WaitForDebugEvent
FindFirstFileA
ReadFileScatter
SetDefaultCommConfigA
GetNumberOfConsoleMouseButtons
GlobalWire
WritePrivateProfileSectionW
WriteProfileStringA
FindCloseChangeNotification
CreateActCtxA
InterlockedPopEntrySList
OutputDebugStringW
InterlockedExchange
SetConsoleTitleW
DefineDosDeviceW
LoadLibraryW
WritePrivateProfileStringW
WaitNamedPipeW
SetConsoleMode
HeapSetInformation
UnregisterWait
PeekConsoleInputA
GetNumberFormatA
DeleteFileA
LoadModule
GetPrivateProfileSectionNamesW
EnumTimeFormatsA
SetLocalTime
FindNextFileA
FindFirstFileW
FreeEnvironmentStringsA
CreateSemaphoreW
OutputDebugStringA
CreateHardLinkW
RaiseException
GetSystemTime
UnlockFile
EnumCalendarInfoExA
MoveFileExA
GetVolumePathNamesForVolumeNameA
SetConsoleScreenBufferSize
SearchPathW
IsBadStringPtrW
GetAtomNameW
GetConsoleAliasExesLengthA
WriteConsoleInputA
LocalLock
SetCommState
EnumSystemLocalesA
GetNumaHighestNodeNumber
SetEndOfFile
ResetWriteWatch
SetUnhandledExceptionFilter
OpenSemaphoreA
GetLargestConsoleWindowSize
GetProfileStringA
ZombifyActCtx
EnumDateFormatsW
SetSystemTimeAdjustment
OpenMutexW
GetComputerNameA
HeapCompact
CommConfigDialogA
OpenMutexA
GetStringTypeA
SetSystemPowerState
FindResourceA
DeleteTimerQueueTimer
EnumResourceNamesW
CreateTimerQueueTimer
GetProcessTimes
RegisterWaitForSingleObject
IsBadReadPtr
GetCurrentProcessId
FatalAppExitW
GetFileAttributesW
lstrcpynW
DisconnectNamedPipe
FillConsoleOutputCharacterA
GetCompressedFileSizeA
GetFullPathNameA
WriteProfileStringW
SetInformationJobObject
GlobalAddAtomA
EnumDateFormatsA
TerminateJobObject
QueryDosDeviceW
LeaveCriticalSection
SetCurrentDirectoryA
SetFileShortNameA
GetBinaryTypeW
KERNEL32.dll
GetMenuItemID
GetCursorInfo
USER32.dll
GetBitmapBits
GDI32.dll
EncodePointer
DecodePointer
IsProcessorFeaturePresent
TlsSetValue
GetCurrentThreadId
GetModuleHandleW
InterlockedIncrement
ExitProcess
HeapValidate
EnterCriticalSection
SetHandleCount
GetStdHandle
InitializeCriticalSectionAndSpinCount
GetFileType
DeleteCriticalSection
GetCurrentProcess
UnhandledExceptionFilter
IsDebuggerPresent
GetModuleFileNameW
QueryPerformanceCounter
GetTickCount
GetSystemTimeAsFileTime
GetEnvironmentStringsW
HeapCreate
WriteFile
GetCPInfo
IsValidCodePage
RtlUnwind
HeapAlloc
GetModuleFileNameA
HeapReAlloc
HeapQueryInformation
SetFilePointer
WideCharToMultiByte
WriteConsoleW
LCMapStringW
GetStringTypeW
FlushFileBuffers
SetStdHandle
CloseHandle
CreateFileW
abcdefghijklmnopqrstuvwxyz
ABCDEFGHIJKLMNOPQRSTUVWXYZ
abcdefghijklmnopqrstuvwxyz
ABCDEFGHIJKLMNOPQRSTUVWXYZ
.?AVbad_exception@std@@
.?AVexception@std@@
.?AVtype_info@@
11111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111
111111111
__FFFDDDD
____FFFDDDF
11111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111
Yzzzzzzzzzz
bbbbbbbbbbbbbbbbbbbb
sssssssss
gMMMMMMMg
MMMMMMMMM
bbbbbbbbbbbbbbbbb
F9!N$B%[!F-T#
}3@%T#8.M
<"W(<.S @#Z
A Y"C+Z!?-T
\N]$mXjOQBbYc[kKiZqP
El^nN[?]Y]OiYcPeXR>^]bZpJ
SOQh3;"Y"C O
MZk<@'M 4&P
}F`LiURI][WBa]
Hatazuyi jubok yib. Tumajuso ninitofu lekixig vabisip. Wocodatepogovi musorojip yinipoxewibu kicaciruvi wafuwonaliy. Fawiturizorafo. Yimic. Mawexatujos. Xapokinotu hojarufamera xuliwipacipim ronihasejepodok miziv. Huramo hoz haruwirivomiy dazewitubag lapibob. Nigegotaruxu hanof sazagomu fedivihogicohaj. Bolelaju kaketikeluf. Sejexi. Mapowasijejuvep. Tuhohilozev gik febo vijemuwexe. Buzagevo fofeta peneh notopelac. Zevomeyaco yamax. Xogoguyayexe. Pacowonefise. Vixidup lefelaxosiriten sapawe zeropoviriro ronowebayap. Pigi febidip nigixe zicerono xez. Zuzixohamed rowumolo. Zimoy voburopuse bizixahayo. Xatawelafugope tuv welumelawev. Sufidezafeles. Zihebiba. Xuzamam xufam luya bujixuvexiled. Xolesefamudibe hihohagahayava. Nileyemumeb gegeku moxozebogukar jodacogoxu. Torunokemice. Jevujabebiw. Duroyi tinevoweme. Monenelovo xin. Debomupip duculepahe. Vice kiduyugukey gigaceyeden. Rafazikacax logejezajag fuzuco. Zugolikewoso. Kipo. Vewedobixiwif kabis fehi yamefeyo jicot. Sofaxipugaz xupasuzon wuzahud yaroja nolofilepe. Zimoledas dulovurefakomoj lilisezimimogay. Zajiros guxacawuyep kadaziy gusudok. Xefekipejemafaw tero. Hiwukogoji vibehaza lixuvewavi. Jevos ragajutisugo womixitutanoku sog. Zawudoy nasihideximu jucohemomaxus jayenof. Zet hagobasukobi pez. Soji jepasihuzine cadubiv biwabazebevuru. Dubohen doxec yuzevitazafuh relonudo. Pekefa vasedegexani. Zemasiyigipon fibukitigusicad yaxakore. Sixodifuzujoh. Relod tozokadenazunod lituroya cocibob. Vuloxagusowe vulukiwukemir fowekovusi kabidowesu ciciled. Panamiyo namizikosoyutav huti vib bajomawizivax. Xecewude yocegohimamidu kejefijuhute. Jir jijefidi ferul fex. Sip puhawilokepe yicaxayiwuw. Foyibogen todo. Xiwobuteyef. Toraya. Jokigacu zirinomucoda bojunuvikuvanis wakuvevoluk suyu. Lumepiyukozetiy hidiButo zamazezebav josuradasiyeke. Mococ. Muzoker higiluhumolujol fejof cab zarujuwukafozoc. Topupofarukuv tugihiyuzesazu rogeyotewuj nehucafeyotodok. Lubalifalumo sijuwik cutirire jifanifepi diwuje. Mezuz dawaketezoz. Mazeboyidamaz lezagenikecu pakusevi lupur wumimeg. Wosojib temimoxavaruseb nojamoduwufi pevimamugirulu buyasacowozok. Zewolutofupeh sohoxekorise jacatiyasiw yayinazokam lawup. Gevuyanal negizayonarob. Vexedasudecifik. Makohota yetopidiseti. Tavive yetuniso gohavifeli mamewute. Xumazafulofaxit lixubigecaku zikivozuromon. Wakivo. Bocebujoxi zizudaxipodis xurutigasiwo lazoyiyij. Razumiliyuru. Voyigizosumi nokovatoyu gopenuyoke. Jakiv bozuriz fayoyi. Kemayofux zuhu lum fuze vamuhurirug. Gadob sayubul. Nutovayiho namesituc hey. Som tinuf zatohu
$3(3,3034383L3P3T3d9
9 9$9(9,9
<<D<L<T<\<d<l<t<|<
6 6$6(6,6064686<6@6D6H6L6P6T6X6\6`6d6h6l6p6t6x6|6
7\7`7h7l7p7t7
8,808H8X8\8p8t8
>&>4>:>D>N>V>_>e>j>p>|>
?$?*?4???G?N?X?^?h?q?
0,080D0Q0V0^0s0x0
1'151G1O1U1p1v1~1
2%2/292J2S2_2g2u2
3-363>3J3O3T3\3f3q3{3
4@4W4c4v4|4
5+5;5K5Q5b5i5o5
6=6R6]6j6
7&7.7W7\7a7i7{7
8(8:8G8M8R8W8\8a8g8l8r8{8
8%909<9B9J9R9`9r9
;.;9;K;b;
;G<a<j<r<
0+10151g1s1
9(9U9Z9_9C:O:|:
=0=<=i=n=s=
9-959E9V9i94:<:C:O:
3`4d4h4l4p4t4x4|4
696G6W6^6m6t6
7#7,757>7B7H7N7T7Z7_7d7j7o7u7~7
8,8O8V8]8
0+1:1E1V1g1n1}1
202=2I2Y2`2s2z2
3A3F3S3X3f3~3
474c5h6m6
7%7.7O7i7
9 9&9,949E9N9
<!<-<C<O<X<^<g<s<|<
1 1*161Q1W1`1q1y1
1(20292I2U2k2w2
3$4*4b4h4
5%6/6;6V6s6}6
889=9O9c9
:0:5:R:W:
>4>9>>>K>d>{>
>%?,?H?M?_?
858V8h8q8}8
01060;0a0j0
1>4H4p4v4
7.858Y8b8
8M9T9l9a:l:v:0;p;
=#=>=N=Z=
=%>+>Y>^>c>
5#6-656:6H6Q6]6i6
:(;-;3;t;
=M>R>W>^>
:$;+;T;X;\;`;d;
1"1>1Z1v1
9/94999t9}9
>=>D>H>L>P>T>X>\>`>
>"?-?H?O?T?X?\?}?
F0L0P0T0X0
6 7$7(7,7074787<7w7
?7?B?e?p?
30D2S2R5g5|5
7&7-7J7g7
7       868;8@8Z8
; ;-;E;m;z;
<"=)=;=B=e=q=|>
2F3K3P3X3
4'4;4G4b4r4~4
7       7E7L7^7e7
8.959D9r9y9
:c:l::<l<
= =$=(=,=0=z=
>$>(>,>M>w>
0=0J0U0j0
3!4&4+4M4h4m4
43585=5f5~5
8$8-8b8g8l8
9$:-:b:g:l:
5(5>5G5T5
7+717L7Y7^7d7q7v7|7
888=8B8G8z8
9 9%9*9S9X9]9b9
93:8:=:B:m:r:w:
;!;&;I;R;
<$=+=5=G=Q=o=t=y=
?-?2?7?_?e?
"0'0,0b0g0l0q0
141E1J1O1T1}1
2"2'2]2b2g2l2
2,31363;3^3g3
5!5(5c5j5y5
6Z6a6k6}6
8*8/858=8G8N8S8Y8d8n8u8~8
>1?:?d?i?n?
2'2Q2V2[2
2:3C3m3r3w3
3"4)4h4q4
6+646^6c6h6
2r3w334P4U4
1 2$2(2h2l2p2
:g:l:q:v:
?$?+?3?;?C?O?X?]?c?m?w?
292h2t2z2
3'3.33393D3N3U3^3e3
4"5'5,5i5r5
7?8K8x8}8
899E9r9w9|9
<,=5=_=d=i=
0%1A1e1q1
2*3/343W3x3}3
>&?/?Y?^?c?
010:0d0i0n0
1?1H1r1w1|1
2 3%3*3c3k3
3*434]4b4g415=5j5o5t5
5&6/6Y6^6c6
???K?x?}?
31494;5D5n5s5x5
88;=;O;H<M<_<
8(8,8084888l8p8t8x8|8
> >7>@>H>O>l>
7%7U7Z7_7;8
>L?P?T?X?\?`?d?h?l?p?t?x?|?
>4>8>X>d>
2 2$2,2@2H2\2x2
? ?$?(?,?0?4?8?H?L?P?T?X?\?`?d?h?l?p?t?x?|?
1$1,141<1D1L1T1\1d1l1t1|1
1@3D3l3x3|3
3 4$4@4`4D7
|@0p0A*gL
x+ZFiCs@n
?jp'Q P6%_`
/8M|BZ:6b
Vo;mV>tNi3fz;V0K2Ovq[4hS<r
0YGZZG]_A[
kU\3zdp*lh
g\P+zH` Bq9P%
@lT=pKo4ns1]<F<@f`I'|F*eNv!Lt
xFW5[yF}*
Ok\)kMi.l
MsT5mTe,nk7m
yG@!y@q8z_
FC+o@a1Hl2
Eu$kU']:[$XSMZ=}E7n]J
#IR0[E' Z
c7lX%(3%7{+
p7?!}"7bgW
        t?%w:   %v      8q
h~CU!! l{BN&
*v5)gD'(}
{!73*|;k8
3*u1{ =0`2?v"y
,l-;v'.~;e
.`0&u)5r;
g([qD)--BB
=z)4gB)(`
q&#&w#&/A@
s}J j\t$;j'H
a+6*t/8kJ/5{
!s/*&CY k
"n53r/)w*
{eE cY!z3e,A
nnK&yRsslx9
jdN zHowh|=
fMN6~u5c+]+Sdr
HcY"yTsAit
%)U4(;afE+
2~Hx:pp=X0Z+
+s[%~Y:|]k3mOk$Xi8gcn
6B8YvgQ2fS-k
=7fV/NJh2qcn
2bX7rP~":
t_pf:}7]1Re
`qJ"bU2xC~"9
4M4Oc`Ba=a
V`~?zG.aW=dTL
;9mG3~Xx4zq?^0Rf
tqJ9bE-yRg;t
fF#E}xBa5Z0dGo0t
mxEi"\q*\4R
,6      };      v-d2{
7~<9i L&B#
┌──(pyr2)─(kali㉿kali)-[~/Downloads]
└─$ EntropyAnalysis --force-cli emu.module.challenge.0x400000.mem
EntropyAnalysis  Copyright (C) 2023, 2024  Maurice Lambert
This program comes with ABSOLUTELY NO WARRANTY.
This is free software, and you are welcome to redistribute it
under certain conditions.
'emu.module.challenge.0x400000.mem' full file entropy analysis:
000000000000-0000001eb000    5.9104953333440635
'emu.module.challenge.0x400000.mem' detailed entropy analysis:
000000000000-000000000800    1.378274124589707
000000004e8f-00000000568f    3.6334138605882464
000000009d1e-00000000a51e    4.494176582295052
00000000ebad-00000000f3ad    7.9011555015874855
000000013a3c-00000001423c    7.9014161160101635
0000000188cb-0000000190cb    7.901498094471325
00000001d75a-00000001df5a    7.912463870321365
0000000225e9-000000022de9    7.910200664440729
000000027478-000000027c78    7.913940472117358
00000002c307-00000002cb07    7.905922995321967
000000031196-000000031996    7.901955450779668
000000036025-000000036825    7.910818712849395
00000003aeb4-00000003b6b4    7.9095377386171934
00000003fd43-000000040543    7.89688569968345
000000044bd2-0000000453d2    7.8971314344328425
000000049a61-00000004a261    7.914999019852765
00000004e8f0-00000004f0f0    7.928355896739543
00000005377f-000000053f7f    7.916199577728225
00000005860e-000000058e0e    7.909532749904469
00000005d49d-00000005dc9d    7.901759462709248
00000006232c-000000062b2c    7.9064307800301545
0000000671bb-0000000679bb    7.899015128851839
00000006c04a-00000006c84a    7.905383356660662
000000070ed9-0000000716d9    7.904326504560102
000000075d68-000000076568    7.912152025748114
00000007abf7-00000007b3f7    7.917676200308597
00000007fa86-000000080286    7.898167251677952
000000084915-000000085115    7.9041824591387035
0000000897a4-000000089fa4    7.9118055127864135
00000008e633-00000008ee33    7.918428000600912
0000000934c2-000000093cc2    7.920494536418558
000000098351-000000098b51    7.894610251841142
00000009d1e0-00000009d9e0    6.160304954069532
0000000a206f-0000000a286f    5.799298959457435
0000000a6efe-0000000a76fe    5.704271735516456
0000000abd8d-0000000ac58d    5.932719349191119
0000000b0c1c-0000000b141c    5.883143697412919
0000000b5aab-0000000b62ab    5.953407400829679
0000000ba93a-0000000bb13a    5.044218970403093
0000000bf7c9-0000000bffc9    0.0
0000000c4658-0000000c4e58    0.0
0000000c94e7-0000000c9ce7    1.5536297200060716
0000000ce376-0000000ceb76    0.0
0000000d3205-0000000d3a05    0.0
0000000d8094-0000000d8894    0.0
0000000dcf23-0000000dd723    0.0
0000000e1db2-0000000e25b2    0.0
0000000e6c41-0000000e7441    0.0
0000000ebad0-0000000ec2d0    0.0
0000000f095f-0000000f115f    0.0
0000000f57ee-0000000f5fee    0.0
0000000fa67d-0000000fae7d    0.0
0000000ff50c-0000000ffd0c    0.0
00000010439b-000000104b9b    0.0
00000010922a-000000109a2a    0.0
00000010e0b9-00000010e8b9    0.0
000000112f48-000000113748    0.0
000000117dd7-0000001185d7    0.0
00000011cc66-00000011d466    0.0
000000121af5-0000001222f5    0.0
000000126984-000000127184    0.0
00000012b813-00000012c013    0.0
0000001306a2-000000130ea2    0.0
000000135531-000000135d31    0.0
00000013a3c0-00000013abc0    0.0
00000013f24f-00000013fa4f    0.0
0000001440de-0000001448de    0.0
000000148f6d-00000014976d    0.0
00000014ddfc-00000014e5fc    6.352420502077608
000000152c8b-00000015348b    4.477868710921537
000000157b1a-00000015831a    5.825546665969605
00000015c9a9-00000015d1a9    7.257601926286546
000000161838-000000162038    7.156922429825555
0000001666c7-000000166ec7    6.6166773013179165
00000016b556-00000016bd56    7.182536648886403
0000001703e5-000000170be5    7.002196442022746
000000175274-000000175a74    5.134671926298967
00000017a103-00000017a903    7.897974057547943
00000017ef92-00000017f792    7.909788059902406
000000183e21-000000184621    7.929813693085201
000000188cb0-0000001894b0    7.877285408851996
00000018db3f-00000018e33f    7.854451818953526
0000001929ce-0000001931ce    7.900748770100371
00000019785d-00000019805d    7.742590928446148
00000019c6ec-00000019ceec    7.420684796776888
0000001a157b-0000001a1d7b    7.430856452957254
0000001a640a-0000001a6c0a    7.853744803188748
0000001ab299-0000001aba99    7.893818132017512
0000001b0128-0000001b0928    7.915462010624559
0000001b4fb7-0000001b57b7    7.118833239229255
0000001b9e46-0000001ba646    2.0222638996039968
0000001becd5-0000001bf4d5    5.625623205440133
0000001c3b64-0000001c4364    6.162037974893843
0000001c89f3-0000001c91f3    4.42797480645606
0000001cd882-0000001ce082    5.705408496721331
0000001d2711-0000001d2f11    5.820417657034243
0000001d75a0-0000001d7da0    0.05368929864558579
0000001dc42f-0000001dcc2f    0.0
0000001e12be-0000001e1abe    0.0
0000001e614d-0000001e694d    0.0
0000001eafdc-0000001eb7dc    0.0

┌──(pyr2)─(kali㉿kali)-[~/Downloads]
└─$ r2 -a x86 -b 32 challenge.exe
WARN: Relocs has not been applied. Please use `-e bin.relocs.apply=true` or `-e bin.cache=true` next time
[0x0049d410]> aa
INFO: Analyze all flags starting with sym. and entry0 (aa)
INFO: Analyze imports (af@@@i)
INFO: Analyze entrypoint (af@ entry0)
INFO: Analyze symbols (af@@@s)
INFO: Recovering variables (afva@@@F)
INFO: Analyze all functions arguments/locals (afva@@@F)
[0x0049d410]> agC
                                       ┌────────────────────┐
                                       │  entry0            │
                                       └────────────────────┘
                                             v
                                             │
      ┌──────────────────────────────────────│
      │                         ┌────────────│
      │                         │            │────────────┐
      │                         │            └──────────────────────────────────────┐
      │                         │                         │                         │
┌────────────────────┐    ┌────────────────────┐    ┌────────────────────┐    ┌────────────────────┐
│  unk.0x49d569      │    │  unk.0x49d51e      │    │  unk.0x49d524      │    │  unk.0x49d534      │
└────────────────────┘    └────────────────────┘    └────────────────────┘    └────────────────────┘
[0x0049d410]> pdf
            ;-- eip:
┌ 375: entry0 ();
│           0x0049d410      51             push ecx
│           0x0049d411      50             push eax
│           0x0049d412      52             push edx
│           0x0049d413      8d0d18000000   lea ecx, [0x18]
│           0x0049d419      648b01         mov eax, dword fs:[ecx]
│           0x0049d41c      01c8           add eax, ecx
│           0x0049d41e      01c8           add eax, ecx
│           0x0049d420      8b00           mov eax, dword [eax]
│           0x0049d422      53             push ebx
│           0x0049d423      8b5808         mov ebx, dword [eax + 8]
│           0x0049d426      83c00c         add eax, 0xc                ; 12
│           0x0049d429      8b10           mov edx, dword [eax]
│           0x0049d42b      8d0a           lea ecx, [edx]
│           0x0049d42d      83c10c         add ecx, 0xc                ; 12
│           0x0049d430      8b01           mov eax, dword [ecx]
│           0x0049d432      56             push esi
│           ; CODE XREF from entry0 @ 0x49d462(x)
│       ┌─> 0x0049d433      8b4818         mov ecx, dword [eax + 0x18]
│       ╎   0x0049d436      83f900         cmp ecx, 0
│      ┌──< 0x0049d439      7425           je 0x49d460
│      │╎   0x0049d43b      8bd0           mov edx, eax
│      │╎   0x0049d43d      83c230         add edx, 0x30               ; 48
│      │╎   0x0049d440      8b12           mov edx, dword [edx]
│      │╎   0x0049d442      8b32           mov esi, dword [edx]
│      │╎   0x0049d444      81e6df00df00   and esi, 0xdf00df
│      │╎   0x0049d44a      8b520c         mov edx, dword [edx + 0xc]
│      │╎   0x0049d44d      c1e208         shl edx, 8
│      │╎   0x0049d450      03d6           add edx, esi
│      │╎   0x0049d452      81c2b5ccbacd   add edx, 0xcdbaccb5
│      │╎   0x0049d458      85d2           test edx, edx
│     ┌───< 0x0049d45a      0f8407000000   je 0x49d467
│     │└──> 0x0049d460      8b00           mov eax, dword [eax]
│     │ └─< 0x0049d462      e9ccffffff     jmp 0x49d433
│     └───> 0x0049d467      e8fd000000     call 0x49d569
│           0x0049d46c      e8ad000000     call 0x49d51e
│           0x0049d471      57             push edi
│           0x0049d472      e8ad000000     call 0x49d524
│           ; CODE XREF from entry0 @ 0x49d490(x)
│       ┌─> 0x0049d477      8b3e           mov edi, dword [esi]
│       ╎   0x0049d479      03f9           add edi, ecx
│       ╎   0x0049d47b      8b470b         mov eax, dword [edi + 0xb]
│       ╎   0x0049d47e      03c0           add eax, eax
│       ╎   0x0049d480      81e8cac6e800   sub eax, 0xe8c6ca
│       ╎   0x0049d486      85c0           test eax, eax
│      ┌──< 0x0049d488      7502           jne 0x49d48c
│     ┌───< 0x0049d48a      eb06           jmp 0x49d492
│     │└──> 0x0049d48c      46             inc esi
│     │ ╎   0x0049d48d      46             inc esi
│     │ ╎   0x0049d48e      46             inc esi
│     │ ╎   0x0049d48f      46             inc esi
│     │ └─< 0x0049d490      ebe5           jmp 0x49d477
│     │     ; CODE XREF from entry0 @ 0x49d48a(x)
│     └───> 0x0049d492      8b4220         mov eax, dword [edx + 0x20]
│           0x0049d495      2bf1           sub esi, ecx
│           0x0049d497      2bf0           sub esi, eax
│           0x0049d499      c1ee01         shr esi, 1
│           0x0049d49c      89d0           mov eax, edx
│           0x0049d49e      83c024         add eax, 0x24               ; 36
│           0x0049d4a1      8b00           mov eax, dword [eax]
│           0x0049d4a3      01f0           add eax, esi
│           0x0049d4a5      03c1           add eax, ecx
│           0x0049d4a7      8b30           mov esi, dword [eax]
│           0x0049d4a9      8b421c         mov eax, dword [edx + 0x1c]
│           0x0049d4ac      81e6ffff0000   and esi, 0xffff
│           0x0049d4b2      c1e602         shl esi, 2
│           0x0049d4b5      03c1           add eax, ecx
│           0x0049d4b7      01f0           add eax, esi
│           0x0049d4b9      8b30           mov esi, dword [eax]
│           0x0049d4bb      29ff           sub edi, edi
│           0x0049d4bd      83c740         add edi, 0x40               ; 64
│           0x0049d4c0      ba00b01b00     mov edx, 0x1bb000
│           0x0049d4c5      51             push ecx
│           0x0049d4c6      b800000300     mov eax, 0x30000
│           0x0049d4cb      03f1           add esi, ecx
│           0x0049d4cd      53             push ebx
│           0x0049d4ce      03d3           add edx, ebx
│           0x0049d4d0      50             push eax
│           0x0049d4d1      54             push esp
│           0x0049d4d2      57             push edi
│           0x0049d4d3      50             push eax
│           0x0049d4d4      52             push edx
│           0x0049d4d5      ffd6           call esi
│           0x0049d4d7      5a             pop edx
│           0x0049d4d8      5b             pop ebx
│           0x0049d4d9      57             push edi
│           0x0049d4da      8d0500801d00   lea eax, [0x1d8000]
│           0x0049d4e0      b9c6231700     mov ecx, 0x1723c6
│           0x0049d4e5      01d8           add eax, ebx
│           0x0049d4e7      03cb           add ecx, ebx
│           0x0049d4e9      8d15c8280000   lea edx, [0x28c8]
│           0x0049d4ef      e840000000     call 0x49d534
│           0x0049d4f4      8d0500b01b00   lea eax, [0x1bb000]
│           0x0049d4fa      b983090000     mov ecx, 0x983              ; 2435
│           0x0049d4ff      ba60ad0100     mov edx, 0x1ad60
│           0x0049d504      03c3           add eax, ebx
│           0x0049d506      8d3541020000   lea esi, [0x241]
│           0x0049d50c      0fafce         imul ecx, esi
│           0x0049d50f      01d9           add ecx, ebx
│           0x0049d511      81c183050000   add ecx, 0x583              ; 1411
│           0x0049d517      e818000000     call 0x49d534
│       ┌─< 0x0049d51c      eb51           jmp 0x49d56f
        │   ; CALL XREF from entry0 @ 0x49d46c(x)
..
        │   ; CALL XREF from entry0 @ 0x49d472(x)
        │   ; CALL XREFS from entry0 @ 0x49d4ef(x), 0x49d517(x)
│       │   ; CODE XREF from entry0 @ 0x49d5d1(x)
│      ┌──> 0x0049d558      90             nop
│      ╎│   0x0049d559      c3             ret
..
       ╎│   ; CALL XREF from entry0 @ 0x49d467(x)
│      ╎│   ; CODE XREF from entry0 @ 0x49d51c(x)
│      ╎└─> 0x0049d56f      8d0d00000010   lea ecx, [0x10000000]
│      ╎    0x0049d575      b800b01b00     mov eax, 0x1bb000
│      ╎    0x0049d57a      8d1506000000   lea edx, [6]
│      ╎    0x0049d580      beaa020000     mov esi, 0x2aa              ; 682
│      ╎    0x0049d585      03c3           add eax, ebx
│      ╎    0x0049d587      0fafd6         imul edx, esi
│      ╎    0x0049d58a      81c204000000   add edx, 4
│      ╎    0x0049d590      29d0           sub eax, edx
│      ╎    0x0049d592      8d10           lea edx, [eax]
│      ╎    0x0049d594      2bd1           sub edx, ecx
│      ╎    0x0049d596      8d0dc6511700   lea ecx, [0x1751c6]
│      ╎    0x0049d59c      01d9           add ecx, ebx
│      ╎    ; CODE XREF from entry0 @ 0x49d5b6(x)
│      ╎┌─> 0x0049d59e      8b31           mov esi, dword [ecx]
│      ╎╎   0x0049d5a0      81f6be44db96   xor esi, 0x96db44be
│      ╎╎   0x0049d5a6      4e             dec esi
│      ╎╎   0x0049d5a7      85f6           test esi, esi
│     ┌───< 0x0049d5a9      740d           je 0x49d5b8
│     │╎╎   0x0049d5ab      03f0           add esi, eax
│     │╎╎   0x0049d5ad      8b3e           mov edi, dword [esi]
│     │╎╎   0x0049d5af      03fa           add edi, edx
│     │╎╎   0x0049d5b1      893e           mov dword [esi], edi
│     │╎╎   0x0049d5b3      83c104         add ecx, 4
│     │╎└─< 0x0049d5b6      ebe6           jmp 0x49d59e
│     └───> 0x0049d5b8      8d0555590000   lea eax, [0x5955]
│      ╎    0x0049d5be      b9c8010000     mov ecx, 0x1c8              ; 456
│      ╎    0x0049d5c3      01c1           add ecx, eax
│      ╎    0x0049d5c5      01d9           add ecx, ebx
│      ╎    0x0049d5c7      81c1310e1c00   add ecx, 0x1c0e31
│      ╎    0x0049d5cd      51             push ecx
│      ╎    0x0049d5ce      8d16           lea edx, [esi]
│      ╎    0x0049d5d0      4f             dec edi
└      └──< 0x0049d5d1      e982ffffff     jmp 0x49d558
[0x0049d410]>  # entry0 ();

                                        ┌─────────────────────────────┐
                                        │  0x49d410                   │
                                        │   ;-- eip:                  │
                                        │ 375: entry0 ();             │
                                        │ push ecx                    │
                                        │ push eax                    │
                                        │ push edx                    │
                                        │ lea ecx, [0x18]             │
                                        │ mov eax, dword fs:[ecx]     │
                                        │ add eax, ecx                │
                                        │ add eax, ecx                │
                                        │ mov eax, dword [eax]        │
                                        │ push ebx                    │
                                        │ mov ebx, dword [eax + 8]    │
                                        │ ; 12                        │
                                        │ add eax, 0xc                │
                                        │ mov edx, dword [eax]        │
                                        │ lea ecx, [edx]              │
                                        │ ; 12                        │
                                        │ add ecx, 0xc                │
                                        │ mov eax, dword [ecx]        │
                                        │ push esi                    │
                                        └─────────────────────────────┘
                                            v
                                            │
                                         ┌──┘
                                ┌──────────┐
                                │        │ │
                                │  ┌───────────────────────────────────────┐
                                │  │  0x49d433                             │
                                │  │ ; CODE XREF from entry0 @ 0x49d462(x) │
                                │  │ mov ecx, dword [eax + 0x18]           │
                                │  │ cmp ecx, 0                            │
                                │  │ je 0x49d460                           │
                                │  └───────────────────────────────────────┘
                                │          f t
                                │          │ │
                                │          │ └─────────────────────────────┐
                                │          │                               │
                                │          │                               │
                                │      ┌───────────────────────────────┐   │
                                │      │  0x49d43b                     │   │
                                │      │ mov edx, eax                  │   │
                                │      │ ; 48                          │   │
                                │      │ add edx, 0x30                 │   │
                                │      │ mov edx, dword [edx]          │   │
                                │      │ mov esi, dword [edx]          │   │
                                │      │ and esi, 0xdf00df             │   │
                                │      │ mov edx, dword [edx + 0xc]    │   │
                                │      │ shl edx, 8                    │   │
                                │      │ add edx, esi                  │   │
                                │      │ add edx, 0xcdbaccb5           │   │
                                │      │ test edx, edx                 │   │
                                │      │ je 0x49d467                   │   │
                                │      └───────────────────────────────┘   │
                                │            t f                           │
                                │            │ │                           │
                                │    ┌───────┘ │                           │
                                │    │         └─────────────────┐         │
                                │    │                           │ ┌───────┘
                                │    │                           │ │
                                │┌────────────────────┐    ┌─────────────────────────┐
                                ││  0x49d467          │    │  0x49d460               │
                                ││ call 0x49d569;[oa] │    │ mov eax, dword [eax]    │
                                ││ call 0x49d51e;[ob] │    │ jmp 0x49d433            │
                                ││ push edi           │    └─────────────────────────┘
                                ││ call 0x49d524;[oc] │        v
                                │└────────────────────┘        │
                                │    v                         │
                                │    │                         │
                                └──────────────────────────────┘
                              ┌──────┘
                              │ ┌─────────────────────────────────┐
                              │ │                                 │
                        ┌───────────────────────────────────────┐ │
                        │  0x49d477                             │ │
                        │ ; CODE XREF from entry0 @ 0x49d490(x) │ │
                        │ mov edi, dword [esi]                  │ │
                        │ add edi, ecx                          │ │
                        │ mov eax, dword [edi + 0xb]            │ │
                        │ add eax, eax                          │ │
                        │ sub eax, 0xe8c6ca                     │ │
                        │ test eax, eax                         │ │
                        │ jne 0x49d48c                          │ │
                        └───────────────────────────────────────┘ │
                                f t                               │
                                │ │                               │
                                │ └────────────┐                  │
                 ┌──────────────┘              │                  │
                 │                             │                  │
             ┌────────────────────┐        ┌────────────────────┐ │
             │  0x49d48a          │        │  0x49d48c          │ │
             │ jmp 0x49d492       │        │ inc esi            │ │
             └────────────────────┘        │ inc esi            │ │
                 v                         │ inc esi            │ │
                 │                         │ inc esi            │ │
                 │                         │ jmp 0x49d477       │ │
                 │                         └────────────────────┘ │
                 │                             v                  │
                 │                             │                  │
        ┌────────┘                             │                  │
        │                                      └──────────────────┘
        │
    ┌───────────────────────────────────────┐
    │  0x49d492                             │
    │ ; CODE XREF from entry0 @ 0x49d48a(x) │
    │ mov eax, dword [edx + 0x20]           │
    │ sub esi, ecx                          │
    │ sub esi, eax                          │
    │ shr esi, 1                            │
    │ mov eax, edx                          │
    │ ; 36                                  │
    │ add eax, 0x24                         │
    │ mov eax, dword [eax]                  │
    │ add eax, esi                          │
    │ add eax, ecx                          │
    │ mov esi, dword [eax]                  │
    │ mov eax, dword [edx + 0x1c]           │
    │ and esi, 0xffff                       │
    │ shl esi, 2                            │
    │ add eax, ecx                          │
    │ add eax, esi                          │
    │ mov esi, dword [eax]                  │
    │ sub edi, edi                          │
    │ ; 64                                  │
    │ add edi, 0x40                         │
    │ mov edx, 0x1bb000                     │
    │ push ecx                              │
    │ mov eax, 0x30000                      │
    │ add esi, ecx                          │
    │ push ebx                              │
    │ add edx, ebx                          │
    │ push eax                              │
    │ push esp                              │
    │ push edi                              │
    │ push eax                              │
    │ push edx                              │
    │ call esi                              │
    │ pop edx                               │
    │ pop ebx                               │
    │ push edi                              │
    │ lea eax, [0x1d8000]                   │
    │ mov ecx, 0x1723c6                     │
    │ add eax, ebx                          │
    │ add ecx, ebx                          │
    │ lea edx, [0x28c8]                     │
    │ call 0x49d534;[od]                    │
    │ lea eax, [0x1bb000]                   │
    │ ; 2435                                │
    │ mov ecx, 0x983                        │
    │ mov edx, 0x1ad60                      │
    │ add eax, ebx                          │
    │ lea esi, [0x241]                      │
    │ imul ecx, esi                         │
    │ add ecx, ebx                          │
    │ ; 1411                                │
    │ add ecx, 0x583                        │
    │ call 0x49d534;[od]                    │
    │ jmp 0x49d56f                          │
    └───────────────────────────────────────┘
        v
        │
        │
    ┌───────────────────────────────────────┐
    │  0x49d56f                             │
    │ ; CODE XREF from entry0 @ 0x49d51c(x) │
    │ lea ecx, [0x10000000]                 │
    │ mov eax, 0x1bb000                     │
    │ lea edx, [6]                          │
    │ ; 682                                 │
    │ mov esi, 0x2aa                        │
    │ add eax, ebx                          │
    │ imul edx, esi                         │
    │ add edx, 4                            │
    │ sub eax, edx                          │
    │ lea edx, [eax]                        │
    │ sub edx, ecx                          │
    │ lea ecx, [0x1751c6]                   │
    │ add ecx, ebx                          │
    └───────────────────────────────────────┘
        v
        │
┌───────────┐
│         │ │
│   ┌───────────────────────────────────────┐
│   │  0x49d59e                             │
│   │ ; CODE XREF from entry0 @ 0x49d5b6(x) │
│   │ mov esi, dword [ecx]                  │
│   │ xor esi, 0x96db44be                   │
│   │ dec esi                               │
│   │ test esi, esi                         │
│   │ je 0x49d5b8                           │
│   └───────────────────────────────────────┘
│           f t
│           │ │
│           │ └────────────────────┐
│    ┌──────┘                      │
│    │                             │
│┌─────────────────────────┐   ┌──────────────────────┐
││  0x49d5ab               │   │  0x49d5b8            │
││ add esi, eax            │   │ lea eax, [0x5955]    │
││ mov edi, dword [esi]    │   │ ; 456                │
││ add edi, edx            │   │ mov ecx, 0x1c8       │
││ mov dword [esi], edi    │   │ add ecx, eax         │
││ add ecx, 4              │   │ add ecx, ebx         │
││ jmp 0x49d59e            │   │ add ecx, 0x1c0e31    │
│└─────────────────────────┘   │ push ecx             │
│    v                         │ lea edx, [esi]       │
│    │                         │ dec edi              │
│    │                         │ jmp 0x49d558         │
│    │                         └──────────────────────┘
│    │                             v
│    │                             │
└────┘                             │
                           ┌───────┘
                           │
                       ┌───────────────────────────────────────┐
                       │  0x49d558                             │
                       │ ; CODE XREF from entry0 @ 0x49d5d1(x) │
                       │ nop                                   │
                       │ ret                                   │
                       └───────────────────────────────────────┘
[0x0049d410]> s 0x49d569
[0x0049d569]> pd 3
            ; CALL XREF from entry0 @ 0x49d467(x)
            0x0049d569      8b413c         mov eax, dword [ecx + 0x3c]
            0x0049d56c      01c8           add eax, ecx
            0x0049d56e      c3             ret
[0x0049d569]> s 0x49d51e
[0x0049d51e]> pd 3
            ; CALL XREF from entry0 @ 0x49d46c(x)
            0x0049d51e      8b5078         mov edx, dword [eax + 0x78]
            0x0049d521      01ca           add edx, ecx
            0x0049d523      c3             ret
[0x0049d51e]> s 0x49d524
[0x0049d524]> pd 6
            ; CALL XREF from entry0 @ 0x49d472(x)
            0x0049d524      e831000000     call 0x49d55a
            0x0049d529      8bf2           mov esi, edx
            0x0049d52b      83c617         add esi, 0x17               ; 23
            0x0049d52e      8b7609         mov esi, dword [esi + 9]
            0x0049d531      03f1           add esi, ecx
            0x0049d533      c3             ret
[0x0049d524]> s 0x49d55a
[0x0049d55a]> pd 7
            0x0049d55a      be00000100     mov esi, 0x10000
        ┌─> 0x0049d55f      8bfe           mov edi, esi
        ╎   0x0049d561      85d7           test edi, edx
        ╎   0x0049d563      4e             dec esi
        ╎   0x0049d564      85f6           test esi, esi
        └─< 0x0049d566      75f7           jne 0x49d55f
            0x0049d568      c3             ret
[0x0049d55a]> s 0x49d534
[0x0049d534]> pd 19
            ; CALL XREFS from entry0 @ 0x49d4ef(x), 0x49d517(x)
        ┌─> 0x0049d534      8d32           lea esi, [edx]
        ╎   0x0049d536      8d31           lea esi, [ecx]
        ╎   0x0049d538      8b36           mov esi, dword [esi]
        ╎   0x0049d53a      85f6           test esi, esi
        ╎   0x0049d53c      81f6be44db96   xor esi, 0x96db44be
        ╎   0x0049d542      39f0           cmp eax, esi
        ╎   0x0049d544      4e             dec esi
        ╎   0x0049d545      8930           mov dword [eax], esi
        ╎   0x0049d547      2bf2           sub esi, edx
        ╎   0x0049d549      41             inc ecx
        ╎   0x0049d54a      83c004         add eax, 4
        ╎   0x0049d54d      41             inc ecx
        ╎   0x0049d54e      41             inc ecx
        ╎   0x0049d54f      83ea04         sub edx, 4
        ╎   0x0049d552      41             inc ecx
        ╎   0x0049d553      83fa00         cmp edx, 0
        └─< 0x0049d556      75dc           jne 0x49d534
            ; CODE XREF from entry0 @ 0x49d5d1(x)
            0x0049d558      90             nop
            0x0049d559      c3             ret
[0x0049d534]>
```

1. Save registers
     - `push ecx`
     - `push eax`
     - `push edx`
     - `push ebx`
     - `push esi`
2. Get the TEB
     - `lea ecx, [0x18]`
     - `mov eax, dword fs:[ecx]`
3. Get the PEB from the PEB
     - `add eax, ecx`
     - `add eax, ecx`
     - `mov eax, dword [eax]`
4. Get the ImageBaseAddress
     - `mov ebx, dword [eax + 8]`
5. Get the Ldr
     - `add eax, 0xc`
     - `mov edx, dword [eax]`
     - `lea ecx, [edx]`
6. Get the first element address (LDR_MODULE \*) of the InLoadOrderModuleList
     - `add ecx, 0xc`
     - `mov eax, dword [ecx]`
7. Get the BaseAddress of the LDR_MODULE and compare to 0
     - `mov ecx, dword [eax + 0x18]`
     - `cmp ecx, 0`, test if BaseAddress is zero, the first LDR_MODULE of InMemoryOrderModuleList is an emty LDR_MODULE (in this case we should not read this empty LDR_MODULE in memory)
     - `je 0x49d460`
     - `mov edx, eax`
8. Get the first 4 bytes (2 characters) of BaseDllName unicode string
     - `add edx, 0x30`
     - `mov edx, dword [edx]`
     - `mov esi, dword [edx]`
9. Check if it's the DLL the attacker want
     - `and esi, 0xdf00df`, to upper characters
     - `mov edx, dword [edx + 0xc]`, get 4 bytes (2 characters) of the BaseDllName unicode string (it's the '3' and '2' in KERNEL32.DLL)
     - `shl edx, 8`, shift of one byte to keep characters value for the followin addition
     - `add edx, esi`, add characters to get 0x3245334b ('K3E2')
     - `add edx, 0xcdbaccb5`, (0x3245334b + 0xcdbaccb5) & 0xffffffff == 0
     - `test edx, edx`, check result is zero
     - `je 0x49d467`, if the last instruction successed continue
10. If is not the DLL or the BaseAddress is 0 (step 7), go to the next InLoadOrderModuleList (Flink) and loop on precedents instructions
     - `mov eax, dword [eax]`
     - `jmp 0x49d433`
11. Get the PE header
     - `call 0x49d569;[oa]`
        - `mov eax, dword [ecx + 0x3c]`
        - `add eax, ecx`
        - `ret`
12. Get the export table
     - `call 0x49d51e`
        - `mov edx, dword [eax + 0x78]`
        - `add edx, ecx`
        - `ret`
13. Save ESI
     - `push esi`
14. Get Name Pointer Table
     - `call 0x49d524`
        - `call 0x49d55a`, set ESI to 0 and EDI to 1 with condition, jump (loop) and decrement
            - `mov esi, 0x10000`
            - `mov edi, esi`
            - `test edi, edx`
            - `dec esi`
            - `test esi, esi`
            - `jne 0x49d55f`
            - `ret`
        - `mov esi, edx`
        - `add esi, 0x17`
        - `mov esi, dword [esi + 9]`, 0x17 + 9 == 32 == 0x20
        - `add esi, ecx`
        - `ret`
15. Identify the `VirtualProtect` function name string
    - Get function name address
        - `mov edi, dword [esi]`
        - `add edi, ecx`
    - Get the 11th, 12th, 13th and 14th bytes of function name
        - `mov eax, dword [edi + 0xb]`, for VirtualProtect: 0x00746365
    - Addition bytes with itself
        - `add eax, eax`, for VirtualProtect: 0xe8c6ca
    - Subtracte the value for VirtualProtect
        - `sub eax, 0xe8c6ca`
    - Compare with 0 to test if it's the VirtualProtect function:
        - `test eax, eax`
        - `jne 0x49d48c`
    - If is not VirtualProtect function, restart the step 15 with the next address
        - `inc esi`
        - `inc esi`
        - `inc esi`
        - `inc esi`
        - `jmp 0x49d477`
16. Get the ordinal function position (get the Name Pointer Table address, subtract BaseAddress and Name Pointer Table address, multiple by 2)
    - `jmp 0x49d492`
    - `mov eax, dword [edx + 0x20]`
    - `sub esi, ecx`
    - `sub esi, eax`
    - `shr esi, 1`
17. Get the ordinal function value (get the ordinal table, add the ordinal function position and the BaseAddress, get the value)
    - `mov eax, edx`
    - `add eax, 0x24`
    - `mov eax, dword [eax]`
    - `add eax, esi`
    - `add eax, ecx`
    - `mov esi, dword [eax]`
18. Get the function address (get address table, get the formatted ordinal value, add BaseAddress, ordinal value, get the function address)
    - `mov eax, dword [edx + 0x1c]`
    - `and esi, 0xffff`
    - `shl esi, 2`
    - `add eax, ecx`
    - `add eax, esi`
    - `mov esi, dword [eax]`
19. Push arguments and call (`VirtualProtect(0x5bb000, 0x30000, 0x40, 0x1211fc4)`)
    - `sub edi, edi`
    - `add edi, 0x40`
    - `mov edx, 0x1bb000`
    - `push ecx`
    - `mov eax, 0x30000`
    - `add esi, ecx`
    - `push ebx`
    - `add edx, ebx`
    - `push eax`
    - `push esp`
    - `push edi`
    - `push eax`
    - `push edx`
    - `call esi`
20. Reset registers value
    - `pop edx`
    - `pop ebx`
    - `push edi`
    - `lea eax, [0x1d8000]`
    - `mov ecx, 0x1723c6`
    - `add eax, ebx`
    - `add ecx, ebx`
    - `lea edx, [0x28c8]`
21. Decrypt data with obfuscation
    - `call 0x49d534`
        - `lea esi, [edx]`, not used (obfuscation)
        - `lea esi, [ecx]`, ECX contains encrypted data address
        - `mov esi, dword [esi]`, get data to decrypt
        - `test esi, esi`, not used (obfuscation)
        - `xor esi, 0x96db44be`, decrypt data
        - `cmp eax, esi`, not used (obfuscation)
        - `dec esi`, decrypt data
        - `mov dword [eax], esi`, write data to buffer
        - `sub esi, edx`, not used (obfuscation)
        - `inc ecx`, increment ECX to get following data to decrypt
        - `add eax, 4`, increment EAX to write following decrypted data
        - `inc ecx`, increment ECX to get following data to decrypt
        - `inc ecx`, increment ECX to get following data to decrypt
        - `sub edx, 4`, decrement EDX because it's the counter for the number of bytes to decrypt
        - `inc ecx`, increment ECX to get following data to decrypt
        - `cmp edx, 0`, if EDX (counter) is zero exit the function
        - `jne 0x49d534`, else loop on the step 21
        - `nop`
        - `ret`
22. Decrypt data with same function than previous
    - `lea eax, [0x1bb000]`
    - `mov ecx, 0x983`
    - `mov edx, 0x1ad60`
    - `add eax, ebx`
    - `lea esi, [0x241]`
    - `imul ecx, esi`
    - `add ecx, ebx`
    - `add ecx, 0x583`
    - `call 0x49d534`
23. Initialize variables
    - `jmp 0x49d56f`
    - `lea ecx, [0x10000000]`
    - `mov eax, 0x1bb000`
    - `lea edx, [6]`
    - `mov esi, 0x2aa`
    - `add eax, ebx`
    - `imul edx, esi`
    - `add edx, 4`
    - `sub eax, edx`
    - `lea edx, [eax]`
    - `sub edx, ecx`
    - `lea ecx, [0x1751c6]`
    - `add ecx, ebx`
24. Loop to decrypt last data
    - `mov esi, dword [ecx]`, get encrypted address from ecx address value
    - `xor esi, 0x96db44be`, decrypt address
    - `dec esi`, decrypt address
    - `test esi, esi`, check if address is NULL
    - `je 0x49d5b8`, if it's NULL exit the loop
    - `add esi, eax`, decrypt address
    - `mov edi, dword [esi]`, get value from address
    - `add edi, edx`, decrypt value
    - `mov dword [esi], edi`, re-write decrypted value
    - `add ecx, 4`, increment position to get next address
    - `jmp 0x49d59e`, loop on the step 24
25. Get the decrypted entry point and push on the top of the stock
    - `lea eax, [0x5955]`
    - `mov ecx, 0x1c8`
    - `add ecx, eax`
    - `add ecx, ebx`
    - `add ecx, 0x1c0e31`
    - `push ecx`
    - `lea edx, [esi]`
    - `dec edi`
    - `jmp 0x49d558`
26. Go to the entry point
    - `nop`
    - `ret`

```
C:\Users\Administrator\Downloads>gdb challenge.exe
Reading symbols from challenge.exe...
(No debugging symbols found in challenge.exe)
(gdb) i files
Symbols from "C:\Users\Administrator\Downloads\challenge.exe".
Local exec file:
        `C:\Users\Administrator\Downloads\challenge.exe', file type pei-i386.
        Entry point: 0x49d410
        0x00401000 - 0x004bc674 is .text
        0x004bd000 - 0x004cac00 is .data
        0x0054a000 - 0x00552128 is .rsrc
        0x00553000 - 0x005ba000 is .reloc
(gdb) i functions
All defined functions:
(gdb) b *0x49d467
Breakpoint 2 at 0x49d467
(gdb) c
Continuing.

Thread 1 hit Breakpoint 2, 0x0049d467 in ?? ()
(gdb) i r eax
eax            0x911120            9507104
(gdb) x/x 0x911138
0x911138:       0x766b0000
(gdb) x/s 0x766b0000
0x766b0000:     "MZ\220"
(gdb) x/4x 0x911150
0x911150:       0x60    0x12    0x91    0x00
(gdb) x/sh 0x00911260
0x911260:       u"KERNEL32.DLL"
(gdb) x/4x 0x911148
0x911148:       0x38    0x12    0x91    0x00
(gdb) x/sh 0x00911238
0x911238:       u"C:\\Windows\\System32\\KERNEL32.DLL"
(gdb) i file
Symbols from "C:\Users\Administrator\Downloads\challenge.exe".
Native process:
        Using the running image of child Thread 5088.0x13f0.
        While running this, GDB does not access memory from...
Local exec file:
        `C:\Users\Administrator\Downloads\challenge.exe', file type pei-i386.
        Entry point: 0x49d410
        0x00401000 - 0x004bc674 is .text
        0x004bd000 - 0x004cac00 is .data
        0x0054a000 - 0x00552128 is .rsrc
        0x00553000 - 0x005ba000 is .reloc
        0x77df1000 - 0x77f1205b is .text in C:\Windows\SysWOW64\ntdll.dll
        0x77f13000 - 0x77f13199 is RT in C:\Windows\SysWOW64\ntdll.dll
        0x77f14000 - 0x77f14371 is PAGE in C:\Windows\SysWOW64\ntdll.dll
        0x77f15000 - 0x77f15e00 is .data in C:\Windows\SysWOW64\ntdll.dll
        0x77f1b000 - 0x77f1d368 is .mrdata in C:\Windows\SysWOW64\ntdll.dll
        0x77f1e000 - 0x77f1e004 is .00cfg in C:\Windows\SysWOW64\ntdll.dll
        0x77f1f000 - 0x77f91268 is .rsrc in C:\Windows\SysWOW64\ntdll.dll
        0x77f92000 - 0x77f971d8 is .reloc in C:\Windows\SysWOW64\ntdll.dll
        0x766c0000 - 0x767251c7 is .text in C:\Windows\SysWOW64\kernel32.dll
        0x76730000 - 0x76759e16 is .rdata in C:\Windows\SysWOW64\kernel32.dll
        0x76760000 - 0x76760c98 is .data in C:\Windows\SysWOW64\kernel32.dll
        0x76770000 - 0x76770034 is .didat in C:\Windows\SysWOW64\kernel32.dll
        0x76780000 - 0x76780520 is .rsrc in C:\Windows\SysWOW64\kernel32.dll
        0x76790000 - 0x76794844 is .reloc in C:\Windows\SysWOW64\kernel32.dll
        0x77001000 - 0x77201be6 is .text in C:\Windows\SysWOW64\KernelBase.dll
        0x77202000 - 0x77203000 is .data in C:\Windows\SysWOW64\KernelBase.dll
        0x77206000 - 0x7720b8de is .idata in C:\Windows\SysWOW64\KernelBase.dll
        0x7720c000 - 0x7720c390 is .didat in C:\Windows\SysWOW64\KernelBase.dll
--Type <RET> for more, q to quit, c to continue without paging--c
        0x7720d000 - 0x7720d548 is .rsrc in C:\Windows\SysWOW64\KernelBase.dll
        0x7720e000 - 0x772428f4 is .reloc in C:\Windows\SysWOW64\KernelBase.dll
        0x75b71000 - 0x75bee850 is .text in C:\Windows\SysWOW64\apphelp.dll
        0x75bef000 - 0x75bf0600 is .data in C:\Windows\SysWOW64\apphelp.dll
        0x75bf1000 - 0x75bf338e is .idata in C:\Windows\SysWOW64\apphelp.dll
        0x75bf4000 - 0x75bf4008 is .didat in C:\Windows\SysWOW64\apphelp.dll
        0x75bf5000 - 0x75c0b788 is .rsrc in C:\Windows\SysWOW64\apphelp.dll
        0x75c0c000 - 0x75c11b0c is .reloc in C:\Windows\SysWOW64\apphelp.dll
        0x779f1000 - 0x77aa0027 is .text in C:\Windows\SysWOW64\user32.dll
        0x77aa1000 - 0x77aa1800 is .data in C:\Windows\SysWOW64\user32.dll
        0x77aa5000 - 0x77aae976 is .idata in C:\Windows\SysWOW64\user32.dll
        0x77aaf000 - 0x77aaf088 is .didat in C:\Windows\SysWOW64\user32.dll
        0x77ab0000 - 0x77b911a0 is .rsrc in C:\Windows\SysWOW64\user32.dll
        0x77b92000 - 0x77b989a4 is .reloc in C:\Windows\SysWOW64\user32.dll
        0x77bd1000 - 0x77bd6c06 is .text in C:\Windows\SysWOW64\win32u.dll
        0x77bd7000 - 0x77be60dc is .rdata in C:\Windows\SysWOW64\win32u.dll
        0x77be7000 - 0x77be7200 is .data in C:\Windows\SysWOW64\win32u.dll
        0x77be8000 - 0x77be83d8 is .rsrc in C:\Windows\SysWOW64\win32u.dll
        0x77be9000 - 0x77be9bbc is .reloc in C:\Windows\SysWOW64\win32u.dll
        0x76fd1000 - 0x76feb2fe is .text in C:\Windows\SysWOW64\gdi32.dll
        0x76fec000 - 0x76fec200 is .data in C:\Windows\SysWOW64\gdi32.dll
        0x76fed000 - 0x76feec12 is .idata in C:\Windows\SysWOW64\gdi32.dll
        0x76fef000 - 0x76fef8cc is .didat in C:\Windows\SysWOW64\gdi32.dll
        0x76ff0000 - 0x76ff03d8 is .rsrc in C:\Windows\SysWOW64\gdi32.dll
        0x76ff1000 - 0x76ff2274 is .reloc in C:\Windows\SysWOW64\gdi32.dll
        0x77bf1000 - 0x77cacb90 is .text in C:\Windows\SysWOW64\gdi32full.dll
        0x77cad000 - 0x77cad400 is .data in C:\Windows\SysWOW64\gdi32full.dll
        0x77cb0000 - 0x77cb5730 is .idata in C:\Windows\SysWOW64\gdi32full.dll
        0x77cb6000 - 0x77cb606c is .didat in C:\Windows\SysWOW64\gdi32full.dll
        0x77cb7000 - 0x77cc89c8 is .rsrc in C:\Windows\SysWOW64\gdi32full.dll
        0x77cc9000 - 0x77ccef38 is .reloc in C:\Windows\SysWOW64\gdi32full.dll
        0x76e11000 - 0x76e81a37 is .text in C:\Windows\SysWOW64\msvcp_win.dll
        0x76e82000 - 0x76e83600 is .data in C:\Windows\SysWOW64\msvcp_win.dll
        0x76e85000 - 0x76e86a22 is .idata in C:\Windows\SysWOW64\msvcp_win.dll
        0x76e87000 - 0x76e87020 is .didat in C:\Windows\SysWOW64\msvcp_win.dll
        0x76e88000 - 0x76e88410 is .rsrc in C:\Windows\SysWOW64\msvcp_win.dll
        0x76e89000 - 0x76e8d53c is .reloc in C:\Windows\SysWOW64\msvcp_win.dll
        0x75fe1000 - 0x760e36e0 is .text in C:\Windows\SysWOW64\ucrtbase.dll
        0x760e4000 - 0x760e5000 is .data in C:\Windows\SysWOW64\ucrtbase.dll
        0x760e6000 - 0x760e742e is .idata in C:\Windows\SysWOW64\ucrtbase.dll
        0x760e8000 - 0x760e8410 is .rsrc in C:\Windows\SysWOW64\ucrtbase.dll
        0x760e9000 - 0x760f2034 is .reloc in C:\Windows\SysWOW64\ucrtbase.dll
        0x76671000 - 0x7668ab63 is .text in C:\Windows\SysWOW64\imm32.dll
        0x7668b000 - 0x7668b200 is .data in C:\Windows\SysWOW64\imm32.dll
        0x7668c000 - 0x7668cd02 is .idata in C:\Windows\SysWOW64\imm32.dll
        0x7668d000 - 0x7668d204 is .didat in C:\Windows\SysWOW64\imm32.dll
        0x7668e000 - 0x76692c40 is .rsrc in C:\Windows\SysWOW64\imm32.dll
        0x76693000 - 0x7669448c is .reloc in C:\Windows\SysWOW64\imm32.dll
(gdb) disass 0x49d569,+6
Dump of assembler code from 0x49d569 to 0x49d56f:
   0x0049d569:  mov    0x3c(%ecx),%eax
   0x0049d56c:  add    %ecx,%eax
   0x0049d56e:  ret
End of assembler dump.
(gdb) disass 0x49d51e,+6
Dump of assembler code from 0x49d51e to 0x49d524:
   0x0049d51e:  mov    0x78(%eax),%edx
   0x0049d521:  add    %ecx,%edx
   0x0049d523:  ret
End of assembler dump.
(gdb) disass 0x49d524,+16
Dump of assembler code from 0x49d524 to 0x49d534:
   0x0049d524:  call   0x49d55a
   0x0049d529:  mov    %edx,%esi
   0x0049d52b:  add    $0x17,%esi
   0x0049d52e:  mov    0x9(%esi),%esi
   0x0049d531:  add    %ecx,%esi
   0x0049d533:  ret
End of assembler dump.
(gdb) disass 0x49d55a,+15
Dump of assembler code from 0x49d55a to 0x49d569:
   0x0049d55a:  mov    $0x10000,%esi
   0x0049d55f:  mov    %esi,%edi
   0x0049d561:  test   %edx,%edi
   0x0049d563:  dec    %esi
   0x0049d564:  test   %esi,%esi
   0x0049d566:  jne    0x49d55f
   0x0049d568:  ret
End of assembler dump.
C:\Users\Administrator\Downloads>gdb challenge.exe
Reading symbols from challenge.exe...
(No debugging symbols found in challenge.exe)
(gdb) b *0x49d433
Breakpoint 1 at 0x49d433
(gdb) r
Starting program: C:\Users\Administrator\Downloads\challenge.exe
[New Thread 5216.0x1430]
[New Thread 5216.0x145c]

Thread 1 hit Breakpoint 1, 0x0049d433 in ?? ()
(gdb) i r eax
eax            0x7f3ea8            8339112
(gdb) x/4x 0x7f3ed0
0x7f3ed0:       0x007f2d60      0x001c001a      0x007f2da2      0x000022cc
(gdb) x/sh 0x007f2d60
0x7f2d60:       u"C:\\Users\\Administrator\\Downloads\\challenge.exe"
(gdb) c
Continuing.

Thread 1 hit Breakpoint 1, 0x0049d433 in ?? ()
(gdb) i r eax
eax            0x7f3d90            8338832
(gdb) x/4x 0x7f3db8
0x7f3db8:       0x70    0x3c    0x7f    0x00
(gdb) x/sh 0x007f3c70
0x7f3c70:       u"C:\\Windows\\SYSTEM32\\ntdll.dll"
(gdb) c
Continuing.

Thread 1 hit Breakpoint 1, 0x0049d433 in ?? ()
(gdb) i r eax
eax            0x7f0ef0            8326896
(gdb) x/4x 0x7f0f18
0x7f0f18:       0x08    0x10    0x7f    0x00
(gdb) 0x007f1008
Undefined command: "0x007f1008".  Try "help".
(gdb) x/sh 0x007f1008
0x7f1008:       u"C:\\Windows\\System32\\KERNEL32.DLL"
(gdb) c
Continuing.
(gdb) b *0x49d433
Breakpoint 1 at 0x49d433
(gdb) r
Starting program: C:\Users\Administrator\Downloads\challenge.exe
[New Thread 2408.0x998]
[New Thread 2408.0xab8]

Thread 1 hit Breakpoint 1, 0x0049d433 in ?? ()
(gdb) x/x $eax+0x18
0xb13ec0:       0x00400000
(gdb) c
Continuing.

Thread 1 hit Breakpoint 1, 0x0049d433 in ?? ()
(gdb) x/x $eax+0x18
0xb13da8:       0x77620000
(gdb) c
Continuing.

Thread 1 hit Breakpoint 1, 0x0049d433 in ?? ()
(gdb) x/x $eax+0x18
0xb10f08:       0x76920000
(gdb) x/4x $eax+0x30
0xb10f20:       0x30    0x10    0xb1    0x00
(gdb) x/sh 0x00b11030
0xb11030:       u"KERNEL32.DLL"
(gdb) x/4x 0x00b11030
0xb11030:       0x4b    0x00    0x45    0x00
(gdb) x/4x 0x00b1103c
0xb1103c:       0x33    0x00    0x32    0x00
(gdb) b *0x0049d477
Breakpoint 2 at 0x49d477
(gdb) c
Continuing.

Thread 1 hit Breakpoint 2, 0x0049d477 in ?? ()
(gdb) i r
eax            0x769200f8          1989279992
ecx            0x76920000          1989279744
edx            0x769b25c0          1989879232
ebx            0x400000            4194304
esp            0x7eff60            0x7eff60
ebp            0x7eff84            0x7eff84
esi            0x769b3f34          1989885748
edi            0x1                 1
eip            0x49d477            0x49d477
eflags         0x202               [ IF ]
cs             0x23                35
ss             0x2b                43
ds             0x2b                43
es             0x2b                43
fs             0x53                83
gs             0x2b                43
(gdb)

C:\Users\Administrator\Downloads>gdb challenge.exe
Reading symbols from challenge.exe...
(No debugging symbols found in challenge.exe)
(gdb) b *0x49d48a
Breakpoint 1 at 0x49d48a
(gdb) r
Starting program: C:\Users\Administrator\Downloads\challenge.exe
[New Thread 6076.0x145c]
[New Thread 6076.0x16b4]

Thread 1 hit Breakpoint 1, 0x0049d48a in ?? ()
(gdb) i r edi
edi            0x7550fb31          1968241457
(gdb) x/s 0x7550fb31
0x7550fb31 <Wow64Transition+121489>:    "VirtualProtect"
(gdb) x/4x $edi+0xb
0x7550fb3c <Wow64Transition+121500>:    0x65    0x63    0x74    0x00
C:\Users\Administrator\Downloads>gdb challenge.exe
Reading symbols from challenge.exe...
(No debugging symbols found in challenge.exe)
(gdb) b *0x49d492
Breakpoint 1 at 0x49d492
(gdb) r
Starting program: C:\Users\Administrator\Downloads\challenge.exe
[New Thread 1948.0x914]
[New Thread 1948.0x12e8]

Thread 1 hit Breakpoint 1, 0x0049d492 in ?? ()
(gdb) i r edx
edx            0x76a825c0          1990731200
(gdb) x/x $edx
0x76a825c0 <Wow64Transition+66848>:     0x00000000
(gdb) x/x $edx+0x20
0x76a825e0 <Wow64Transition+66880>:     0x00093f34
(gdb) si
0x0049d495 in ?? ()
(gdb) i r eax
eax            0x93f34             606004
(gdb) i r
eax            0x93f34             606004
ecx            0x769f0000          1990131712
edx            0x76a825c0          1990731200
ebx            0x400000            4194304
esp            0x7eff60            0x7eff60
ebp            0x7eff84            0x7eff84
esi            0x76a856a4          1990743716
edi            0x76a8fb31          1990785841
...
(gdb) si
0x0049d497 in ?? ()
(gdb)
0x0049d499 in ?? ()
(gdb) si
0x0049d49c in ?? ()
(gdb) i r
eax            0x93f34             606004
ecx            0x769f0000          1990131712
edx            0x76a825c0          1990731200
ebx            0x400000            4194304
esp            0x7eff60            0x7eff60
ebp            0x7eff84            0x7eff84
esi            0xbb8               3000
edi            0x76a8fb31          1990785841
...
(gdb) b *0x0049d4e9
Breakpoint 2 at 0x49d4e9
(gdb) c
Continuing.
[New Thread 1948.0xd44]

Thread 1 hit Breakpoint 2, 0x0049d4e9 in ?? ()
(gdb) i r
eax            0x5d8000            6127616
ecx            0x5723c6            5710790
edx            0x2                 2
ebx            0x400000            4194304
esp            0x7eff58            0x7eff58
ebp            0x7eff84            0x7eff84
esi            0x76a06dd0          1990225360
edi            0x40                64
...
(gdb)
```

```python
from miasm.analysis.sandbox import Sandbox_Win_x86_32
from miasm.core.locationdb import LocationDB
from miasm.jitter.loader.pe import vm2pe

from sys import stderr, setrecursionlimit

parser = Sandbox_Win_x86_32.parser(description="PE sandboxer")
parser.add_argument("filename", help="PE Filename")
options = parser.parse_args()

loc_db = LocationDB()
sb = Sandbox_Win_x86_32(loc_db, options.filename, options, globals())

def stop(jitter):
    print("Dump pe...")
    vm2pe(sb.jitter, "out.bin", libs=sb.libs, e_orig=sb.pe)
    return False

def my_disasm_callback(mdis, cur_bloc, offset_to_dis):
    if minimum <= cur_bloc.lines[0].offset and maximum >= cur_bloc.lines[0].offset:
        return
    # for line in cur_bloc.lines:
    #      print(line)
    # if len(cur_bloc.lines) != 2:
    #    return
    # last_instr = cur_bloc.lines[-1]
    # if last_instr.name != "RET":
    #     return
    # instr = cur_bloc.lines[-2]
    # if instr.name != "NOP":
    #     return
    # setrecursionlimit(100000)
    # disassembly = mdis.dis_multiblock(offset=cur_bloc.lines[0].offset)
    # with open("malware.dot", "w") as file:
    #     file.write(disassembly.dot())
    stop(sb.jitter)
    exit()
    # sb.jitter.add_breakpoint(cur_bloc.lines[1].offset, stop)
    # sb.jitter.add_breakpoint(sb.jitter.cpu.ECX, stop)

mdis = sb.jitter.jit.mdis
disassembly = mdis.dis_multiblock(offset=sb.entry_point)
mdis.dis_block_callback = my_disasm_callback

with open("packer.dot", "w") as file:
    file.write(disassembly.dot())

minimum = 0xffffffff
maximum = 0
for block in disassembly.blocks:
    for line in block.lines:
        maximum = max(maximum, line.offset)
        minimum = min(minimum, line.offset)

sb.run()
```

```
┌──(kali㉿kali)-[~/Downloads]
└─$ mount -o remount,size=5G /tmp/

┌──(kali㉿kali)-[~/Downloads]
└─$ python run_aspack.py -y -s -l -b challenge.exe
[INFO    ]: Loading module 'ntdll.dll'
[INFO    ]: Loading module 'kernel32.dll'
[INFO    ]: Loading module 'user32.dll'
[INFO    ]: Loading module 'ole32.dll'
[INFO    ]: Loading module 'urlmon.dll'
[INFO    ]: Loading module 'ws2_32.dll'
[INFO    ]: Loading module 'advapi32.dll'
[INFO    ]: Loading module 'psapi.dll'
[WARNING ]: Create dummy entry for 'gdi32.dll'
[WARNING ]: Create dummy entry for 'msvcrt.dll'
[WARNING ]: Create dummy entry for 'rpcrt4.dll'
[WARNING ]: Create dummy entry for 'oleaut32.dll'
[WARNING ]: Create dummy entry for 'shlwapi.dll'
[WARNING ]: Create dummy entry for 'iertutil.dll'
[WARNING ]: Create dummy entry for 'ws2help.dll'
[INFO    ]: Add module 400000 'challenge.exe'
[INFO    ]: Add module 7c910000 'ntdll.dll'
[INFO    ]: Add module 7c800000 'kernel32.dll'
[INFO    ]: Add module 7e390000 'user32.dll'
[INFO    ]: Add module 774a0000 'ole32.dll'
[INFO    ]: Add module 45180000 'urlmon.dll'
[INFO    ]: Add module 719f0000 'ws2_32.dll'
[INFO    ]: Add module 77da0000 'advapi32.dll'
[INFO    ]: Add module 76ba0000 'psapi.dll'
[INFO    ]: kernel32_VirtualProtect(lpvoid=0x5bb000, dwsize=0x30000, flnewprotect=0x40, lpfloldprotect=0x13ffcc) ret addr: 0x49d4d7
[WARNING ]: create page 553000 7
[WARNING ]: create page 5bb000 7
...

┌──(kali㉿kali)-[~/Downloads]
└─$
```

- https://www.virustotal.com/gui/file/b0d41e9b8c941d207a0958b92f57083dd9b9246958bd32e2e6e90c4ee0e12419/detection
    - 65 / 74
    - Popular threat label: virus.expiro/gen8
    - Threat categories: virus, trojan, ransomware
    - Family labels: expiro, gen8, stop
    - Dates:
        - Creation Time: 2020-03-23 01:28:10 UTC
        - First Seen In The Wild: 2022-05-31 09:24:05 UTC
        - First Submission: 2021-12-18 13:22:30 UTC
        - Last Submission: 2024-09-06 15:26:29 UTC
        - Last Analysis: 2024-09-06 15:26:29 UTC

## Malware

```
┌──(kali㉿kali)-[~/Downloads]
└─$ strings -9 out.bin                 
wugehecujijiyigawiniban
harewiniritefizicojohunizufadero
jasenizihowicefohayuzesemanehuxi
Cuvoke noteyefuhepiko
nasecolokig
xotemopefobenokikohepecehojeniloparejevozisidozesiyagaxumosulenak
Yutuviya xexurohev
Sewonesayeyijaj medujecurodop
Napotage kivocakeh vupi yujugu yayo
suzahizanuwaronaxolugupet
mivufuhasekineyemawunadudujoxeridefenesu
kuxebowahukafiganazixosalumoxudato
yulinamukogibijuridorevotiwudadasemezabeme
Dofikicoyogeyay jorilipu sivic piyibekepupez heronujoceyar
Zuya babetaroj
Werawoko modi vatuju
Zuvaxucefijahi
Totalive noviyalogi
Fuvavajojefow gur reb
cusaxuvucetijuhipamihamivadadamiy
f:\dd\vctools\crt_bld\self_x86\crt\src\onexit.c
f:\dd\vctools\crt_bld\self_x86\crt\src\tidtable.c
FlsSetValue
FlsGetValue
CorExitProcess
Error: memory allocation: bad memory block type.
Invalid allocation size: %Iu bytes.
Client hook allocation failure.
Client hook allocation failure at file %hs line %d.
Error: possible heap corruption at or near 0x%p
The Block at 0x%p was allocated by aligned routines, use _aligned_realloc()
Error: memory allocation: bad memory block type.
Memory allocated at %hs(%d).
Invalid allocation size: %Iu bytes.
Memory allocated at %hs(%d).
Client hook re-allocation failure.
Client hook re-allocation failure at file %hs line %d.
HEAP CORRUPTION DETECTED: after %hs block (#%d) at 0x%p.
CRT detected that the application wrote to memory after end of heap buffer.
HEAP CORRUPTION DETECTED: after %hs block (#%d) at 0x%p.
CRT detected that the application wrote to memory after end of heap buffer.
Memory allocated at %hs(%d).
HEAP CORRUPTION DETECTED: before %hs block (#%d) at 0x%p.
CRT detected that the application wrote to memory before start of heap buffer.
HEAP CORRUPTION DETECTED: before %hs block (#%d) at 0x%p.
CRT detected that the application wrote to memory before start of heap buffer.
Memory allocated at %hs(%d).
Client hook free failure.
The Block at 0x%p was allocated by aligned routines, use _aligned_free()
%hs located at 0x%p is %Iu bytes long.
%hs located at 0x%p is %Iu bytes long.
Memory allocated at %hs(%d).
HEAP CORRUPTION DETECTED: on top of Free block at 0x%p.
CRT detected that the application wrote to a heap buffer that was freed.
HEAP CORRUPTION DETECTED: on top of Free block at 0x%p.
CRT detected that the application wrote to a heap buffer that was freed.
Memory allocated at %hs(%d).
_heapchk fails with unknown return value!
_heapchk fails with _HEAPBADPTR.
_heapchk fails with _HEAPBADEND.
_heapchk fails with _HEAPBADNODE.
_heapchk fails with _HEAPBADBEGIN.
Bad memory block found at 0x%p.
Bad memory block found at 0x%p.
Memory allocated at %hs(%d).
Object dump complete.
crt block at 0x%p, subtype %x, %Iu bytes long.
normal block at 0x%p, %Iu bytes long.
client block at 0x%p, subtype %x, %Iu bytes long.
%hs(%d) : 
#File Error#(%d) : 
Dumping objects ->
 Data: <%s> %s
Detected memory leaks!
f:\dd\vctools\crt_bld\self_x86\crt\src\_file.c
f:\dd\vctools\crt_bld\self_x86\crt\src\_sftbuf.c
f:\dd\vctools\crt_bld\self_x86\crt\src\ioinit.c
f:\dd\vctools\crt_bld\self_x86\crt\src\stdenvp.c
f:\dd\vctools\crt_bld\self_x86\crt\src\stdargv.c
f:\dd\vctools\crt_bld\self_x86\crt\src\w_env.c
f:\dd\vctools\crt_bld\self_x86\crt\src\mbctype.c
dddd, MMMM dd, yyyy
September
Wednesday
_nextafter
f:\dd\vctools\crt_bld\self_x86\crt\src\mlock.c
Assertion Failed
Microsoft Visual C++ Debug Library
_CrtDbgReport: String too long or IO Error
Debug %s!
Program: %s%s%s%s%s%s%s%s%s%s%s%s
(Press Retry to debug the application)
Expression: 
For information on how your program can cause an assertion
failure, see the Visual C++ documentation on asserts.
<program name unknown>
f:\dd\vctools\crt_bld\self_x86\crt\src\_getbuf.c
%s(%d) : %s
Assertion failed!
Assertion failed: 
<file unknown>
Second Chance Assertion Failed: File 
_CrtDbgReport: String too long or Invalid characters in String
GetProcessWindowStation
GetUserObjectInformationW
GetLastActivePopup
GetActiveWindow
MessageBoxW
 !"#$%&'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\]^_`abcdefghijklmnopqrstuvwxyz{|}~
 !"#$%&'()*+,-./0123456789:;<=>?@abcdefghijklmnopqrstuvwxyz[\]^_`abcdefghijklmnopqrstuvwxyz{|}~
 !"#$%&'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\]^_`ABCDEFGHIJKLMNOPQRSTUVWXYZ{|}~
GetUserObjectInformationA
MessageBoxA
f:\dd\vctools\crt_bld\self_x86\crt\src\output.c
bad exception
Unknown exception
 Complete Object Locator'
 Class Hierarchy Descriptor'
 Base Class Array'
 Base Class Descriptor at (
 Type Descriptor'
`local static thread guard'
`managed vector copy constructor iterator'
`vector vbase copy constructor iterator'
`vector copy constructor iterator'
`dynamic atexit destructor for '
`dynamic initializer for '
`eh vector vbase copy constructor iterator'
`eh vector copy constructor iterator'
`managed vector destructor iterator'
`managed vector constructor iterator'
`placement delete[] closure'
`placement delete closure'
`omni callsig'
 delete[]
`local vftable constructor closure'
`local vftable'
`udt returning'
`copy constructor closure'
`eh vector vbase constructor iterator'
`eh vector destructor iterator'
`eh vector constructor iterator'
`virtual displacement map'
`vector vbase constructor iterator'
`vector destructor iterator'
`vector constructor iterator'
`scalar deleting destructor'
`default constructor closure'
`vector deleting destructor'
`vbase destructor'
`local static guard'
`vbtable'
`vftable'
__unaligned
__restrict
__clrcall
__fastcall
__thiscall
__stdcall
C:\moz\vidaj.pdb
alarW_dRo
qP.j]LU>Y
0jnZ=<::SK
m6YiFq_3r
jWlsuybM*h
t%WD`a$-{
z&F+G[PjMq
4r(>z'R|5
t\{\yjivc
.FGET<Z!(
=}>b[wo O
wfiGdwd6Gv"
K\jF8GzF,
@s(     P=CWs
I[ck{T/}1
$GKL0V6cX
I3s*vy#Dv
*{o fpoG-
"''%$"kpulF
01}N#nQ<wY
ZPkhJE?($xo
lV|UB-"bA7
^#zW_{hN_
l?KP9,H%W4Q
L[C^p-*(p
L}#;wiF^W
w|Q-=JT#T
7bh!:ih>3
p/}3B)[<&
nGm     ]&R&G
Q+/O7Jz7u-
 D\.WM06)
tS8#TRS AYv}
:Ei^J/qQkl2f
T_%=x~1q#
1v&gY;1/Ud
+F.jf/H:wh%
&UMKxkJ>n
9YS'a(8]T
S?&$!&>}jm.
HD1Me{}_]
cXBgPd<y%
zk$H<9xo!!
{xqA:6!\%
wB'f?nq'6
LoY&21iG_2_
Pt9Dp/V<F
OpenFileMappingA
FindFirstVolumeW
TerminateProcess
GetExitCodeProcess
GetVersionExA
VerifyVersionInfoA
CopyFileExA
GetConsoleMode
GetConsoleCP
VerLanguageNameA
GetDriveTypeW
FindFirstChangeNotificationW
FreeEnvironmentStringsW
RequestWakeupLatency
SetVolumeMountPointA
GetLongPathNameA
CopyFileW
TlsGetValue
GetConsoleCursorInfo
LocalHandle
SystemTimeToTzSpecificLocalTime
GetProcessShutdownParameters
MultiByteToWideChar
LocalUnlock
GetNamedPipeHandleStateW
BuildCommDCBAndTimeoutsW
GetProcAddress
GetModuleHandleA
GlobalAlloc
MoveFileA
GetCommandLineW
InterlockedDecrement
DeleteFileW
GetVolumePathNamesForVolumeNameW
GetPrivateProfileStringA
GetPrivateProfileIntA
GetProcessHeaps
CreateNamedPipeA
SetFileShortNameW
GetStartupInfoW
GetEnvironmentVariableA
GetCPInfoExA
GetWindowsDirectoryA
GetSystemWow64DirectoryA
GetLastError
WriteProfileSectionW
GetCalendarInfoA
SetLastError
GetExitCodeThread
WaitForDebugEvent
FindFirstFileA
ReadFileScatter
SetDefaultCommConfigA
GetNumberOfConsoleMouseButtons
GlobalWire
WritePrivateProfileSectionW
WriteProfileStringA
FindCloseChangeNotification
CreateActCtxA
InterlockedPopEntrySList
OutputDebugStringW
InterlockedExchange
SetConsoleTitleW
DefineDosDeviceW
LoadLibraryW
WritePrivateProfileStringW
WaitNamedPipeW
SetConsoleMode
HeapSetInformation
UnregisterWait
PeekConsoleInputA
GetNumberFormatA
DeleteFileA
LoadModule
GetPrivateProfileSectionNamesW
EnumTimeFormatsA
SetLocalTime
FindNextFileA
FindFirstFileW
FreeEnvironmentStringsA
CreateSemaphoreW
OutputDebugStringA
CreateHardLinkW
RaiseException
GetSystemTime
UnlockFile
EnumCalendarInfoExA
MoveFileExA
GetVolumePathNamesForVolumeNameA
SetConsoleScreenBufferSize
SearchPathW
IsBadStringPtrW
GetAtomNameW
GetConsoleAliasExesLengthA
WriteConsoleInputA
LocalLock
SetCommState
EnumSystemLocalesA
GetNumaHighestNodeNumber
SetEndOfFile
ResetWriteWatch
SetUnhandledExceptionFilter
OpenSemaphoreA
GetLargestConsoleWindowSize
GetProfileStringA
ZombifyActCtx
EnumDateFormatsW
SetSystemTimeAdjustment
OpenMutexW
GetComputerNameA
HeapCompact
CommConfigDialogA
OpenMutexA
GetStringTypeA
SetSystemPowerState
FindResourceA
DeleteTimerQueueTimer
EnumResourceNamesW
CreateTimerQueueTimer
GetProcessTimes
RegisterWaitForSingleObject
IsBadReadPtr
GetCurrentProcessId
FatalAppExitW
GetFileAttributesW
lstrcpynW
DisconnectNamedPipe
FillConsoleOutputCharacterA
GetCompressedFileSizeA
GetFullPathNameA
WriteProfileStringW
SetInformationJobObject
GlobalAddAtomA
EnumDateFormatsA
TerminateJobObject
QueryDosDeviceW
LeaveCriticalSection
SetCurrentDirectoryA
SetFileShortNameA
GetBinaryTypeW
KERNEL32.dll
GetMenuItemID
GetCursorInfo
USER32.dll
GetBitmapBits
GDI32.dll
EncodePointer
DecodePointer
IsProcessorFeaturePresent
TlsSetValue
GetCurrentThreadId
GetModuleHandleW
InterlockedIncrement
ExitProcess
HeapValidate
EnterCriticalSection
SetHandleCount
GetStdHandle
InitializeCriticalSectionAndSpinCount
GetFileType
DeleteCriticalSection
GetCurrentProcess
UnhandledExceptionFilter
IsDebuggerPresent
GetModuleFileNameW
QueryPerformanceCounter
GetTickCount
GetSystemTimeAsFileTime
GetEnvironmentStringsW
HeapCreate
WriteFile
GetCPInfo
IsValidCodePage
RtlUnwind
HeapAlloc
GetModuleFileNameA
HeapReAlloc
HeapQueryInformation
SetFilePointer
WideCharToMultiByte
WriteConsoleW
LCMapStringW
GetStringTypeW
FlushFileBuffers
SetStdHandle
CloseHandle
CreateFileW
                          
abcdefghijklmnopqrstuvwxyz
ABCDEFGHIJKLMNOPQRSTUVWXYZ
                          
abcdefghijklmnopqrstuvwxyz
ABCDEFGHIJKLMNOPQRSTUVWXYZ
.?AVbad_exception@std@@
.?AVexception@std@@
.?AVtype_info@@
11111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111
111111111
__FFFDDDD
____FFFDDDF
11111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111
Yzzzzzzzzzz
bbbbbbbbbbbbbbbbbbbb
sssssssss
gMMMMMMMg
MMMMMMMMM
bbbbbbbbbbbbbbbbb
F9!N$B%[!F-T#
}3@%T#8.M
<"W(<.S @#Z
A Y"C+Z!?-T
\N]$mXjOQBbYc[kKiZqP
El^nN[?]Y]OiYcPeXR>^]bZpJ
SOQh3;"Y"C O
MZk<@'M 4&P
}F`LiURI][WBa]
Hatazuyi jubok yib. Tumajuso ninitofu lekixig vabisip. Wocodatepogovi musorojip yinipoxewibu kicaciruvi wafuwonaliy. Fawiturizorafo. Yimic. Mawexatujos. Xapokinotu hojarufamera xuliwipacipim ronihasejepodok miziv. Huramo hoz haruwirivomiy dazewitubag lapibob. Nigegotaruxu hanof sazagomu fedivihogicohaj. Bolelaju kaketikeluf. Sejexi. Mapowasijejuvep. Tuhohilozev gik febo vijemuwexe. Buzagevo fofeta peneh notopelac. Zevomeyaco yamax. Xogoguyayexe. Pacowonefise. Vixidup lefelaxosiriten sapawe zeropoviriro ronowebayap. Pigi febidip nigixe zicerono xez. Zuzixohamed rowumolo. Zimoy voburopuse bizixahayo. Xatawelafugope tuv welumelawev. Sufidezafeles. Zihebiba. Xuzamam xufam luya bujixuvexiled. Xolesefamudibe hihohagahayava. Nileyemumeb gegeku moxozebogukar jodacogoxu. Torunokemice. Jevujabebiw. Duroyi tinevoweme. Monenelovo xin. Debomupip duculepahe. Vice kiduyugukey gigaceyeden. Rafazikacax logejezajag fuzuco. Zugolikewoso. Kipo. Vewedobixiwif kabis fehi yamefeyo jicot. Sofaxipugaz xupasuzon wuzahud yaroja nolofilepe. Zimoledas dulovurefakomoj lilisezimimogay. Zajiros guxacawuyep kadaziy gusudok. Xefekipejemafaw tero. Hiwukogoji vibehaza lixuvewavi. Jevos ragajutisugo womixitutanoku sog. Zawudoy nasihideximu jucohemomaxus jayenof. Zet hagobasukobi pez. Soji jepasihuzine cadubiv biwabazebevuru. Dubohen doxec yuzevitazafuh relonudo. Pekefa vasedegexani. Zemasiyigipon fibukitigusicad yaxakore. Sixodifuzujoh. Relod tozokadenazunod lituroya cocibob. Vuloxagusowe vulukiwukemir fowekovusi kabidowesu ciciled. Panamiyo namizikosoyutav huti vib bajomawizivax. Xecewude yocegohimamidu kejefijuhute. Jir jijefidi ferul fex. Sip puhawilokepe yicaxayiwuw. Foyibogen todo. Xiwobuteyef. Toraya. Jokigacu zirinomucoda bojunuvikuvanis wakuvevoluk suyu. Lumepiyukozetiy hidiButo zamazezebav josuradasiyeke. Mococ. Muzoker higiluhumolujol fejof cab zarujuwukafozoc. Topupofarukuv tugihiyuzesazu rogeyotewuj nehucafeyotodok. Lubalifalumo sijuwik cutirire jifanifepi diwuje. Mezuz dawaketezoz. Mazeboyidamaz lezagenikecu pakusevi lupur wumimeg. Wosojib temimoxavaruseb nojamoduwufi pevimamugirulu buyasacowozok. Zewolutofupeh sohoxekorise jacatiyasiw yayinazokam lawup. Gevuyanal negizayonarob. Vexedasudecifik. Makohota yetopidiseti. Tavive yetuniso gohavifeli mamewute. Xumazafulofaxit lixubigecaku zikivozuromon. Wakivo. Bocebujoxi zizudaxipodis xurutigasiwo lazoyiyij. Razumiliyuru. Voyigizosumi nokovatoyu gopenuyoke. Jakiv bozuriz fayoyi. Kemayofux zuhu lum fuze vamuhurirug. Gadob sayubul. Nutovayiho namesituc hey. Som tinuf zatohu
$3(3,3034383L3P3T3d9
9 9$9(9,9
<<D<L<T<\<d<l<t<|<
6 6$6(6,6064686<6@6D6H6L6P6T6X6\6`6d6h6l6p6t6x6|6
7\7`7h7l7p7t7
8,808H8X8\8p8t8
>&>4>:>D>N>V>_>e>j>p>|>
?$?*?4???G?N?X?^?h?q?
0,080D0Q0V0^0s0x0
1'151G1O1U1p1v1~1
2%2/292J2S2_2g2u2
3-363>3J3O3T3\3f3q3{3
4@4W4c4v4|4
5+5;5K5Q5b5i5o5
6=6R6]6j6
7&7.7W7\7a7i7{7
8(8:8G8M8R8W8\8a8g8l8r8{8
8%909<9B9J9R9`9r9
;.;9;K;b;
;G<a<j<r<
0+10151g1s1
9(9U9Z9_9C:O:|:
=0=<=i=n=s=
9-959E9V9i94:<:C:O:
3`4d4h4l4p4t4x4|4
696G6W6^6m6t6
7#7,757>7B7H7N7T7Z7_7d7j7o7u7~7
8,8O8V8]8
0+1:1E1V1g1n1}1
202=2I2Y2`2s2z2
3A3F3S3X3f3~3
474c5h6m6
7%7.7O7i7
9 9&9,949E9N9
<!<-<C<O<X<^<g<s<|<
1 1*161Q1W1`1q1y1
1(20292I2U2k2w2
3$4*4b4h4
5%6/6;6V6s6}6
889=9O9c9
:0:5:R:W:
>4>9>>>K>d>{>
>%?,?H?M?_?
858V8h8q8}8
01060;0a0j0
1>4H4p4v4
7.858Y8b8
8M9T9l9a:l:v:0;p;
=#=>=N=Z=
=%>+>Y>^>c>
5#6-656:6H6Q6]6i6
:(;-;3;t;
=M>R>W>^>
:$;+;T;X;\;`;d;
1"1>1Z1v1
9/94999t9}9
>=>D>H>L>P>T>X>\>`>
>"?-?H?O?T?X?\?}?
F0L0P0T0X0
6 7$7(7,7074787<7w7
?7?B?e?p?
30D2S2R5g5|5
7&7-7J7g7
7       868;8@8Z8
; ;-;E;m;z;
<"=)=;=B=e=q=|>
2F3K3P3X3
4'4;4G4b4r4~4
7       7E7L7^7e7
8.959D9r9y9
:c:l::<l<
= =$=(=,=0=z=
>$>(>,>M>w>
0=0J0U0j0
3!4&4+4M4h4m4
43585=5f5~5
8$8-8b8g8l8
9$:-:b:g:l:
5(5>5G5T5
7+717L7Y7^7d7q7v7|7
888=8B8G8z8
9 9%9*9S9X9]9b9
93:8:=:B:m:r:w:
;!;&;I;R;
<$=+=5=G=Q=o=t=y=
?-?2?7?_?e?
"0'0,0b0g0l0q0
141E1J1O1T1}1
2"2'2]2b2g2l2
2,31363;3^3g3
5!5(5c5j5y5
6Z6a6k6}6
8*8/858=8G8N8S8Y8d8n8u8~8
>1?:?d?i?n?
2'2Q2V2[2
2:3C3m3r3w3
3"4)4h4q4
6+646^6c6h6
2r3w334P4U4
1 2$2(2h2l2p2
:g:l:q:v:
?$?+?3?;?C?O?X?]?c?m?w?
292h2t2z2
3'3.33393D3N3U3^3e3
4"5'5,5i5r5
7?8K8x8}8
899E9r9w9|9
<,=5=_=d=i=
0%1A1e1q1
2*3/343W3x3}3
>&?/?Y?^?c?
010:0d0i0n0
1?1H1r1w1|1
2 3%3*3c3k3
3*434]4b4g415=5j5o5t5
5&6/6Y6^6c6
???K?x?}?
31494;5D5n5s5x5
88;=;O;H<M<_<
8(8,8084888l8p8t8x8|8
> >7>@>H>O>l>
7%7U7Z7_7;8
>L?P?T?X?\?`?d?h?l?p?t?x?|?
>4>8>X>d>
2 2$2,2@2H2\2x2
? ?$?(?,?0?4?8?H?L?P?T?X?\?`?d?h?l?p?t?x?|?
1$1,141<1D1L1T1\1d1l1t1|1
1@3D3l3x3|3
3 4$4@4`4D7
|@0p0A*gL
x+ZFiCs@n
?jp'Q P6%_`
/8M|BZ:6b
Vo;mV>tNi3fz;V0K2Ovq[4hS<r
0YGZZG]_A[
kU\3zdp*lh
g\P+zH` Bq9P%
@lT=pKo4ns1]<F<@f`I'|F*eNv!Lt
xFW5[yF}*
Ok\)kMi.l
MsT5mTe,nk7m
yG@!y@q8z_
FC+o@a1Hl2
Eu$kU']:[$XSMZ=}E7n]J
#IR0[E' Z
c7lX%(3%7{+
p7?!}"7bgW
        t?%w:   %v      8q
h~CU!! l{BN&
*v5)gD'(}
{!73*|;k8
3*u1{ =0`2?v"y
,l-;v'.~;e
.`0&u)5r;
g([qD)--BB
=z)4gB)(`
q&#&w#&/A@
s}J j\t$;j'H
a+6*t/8kJ/5{
!s/*&CY k
"n53r/)w*
{eE cY!z3e,A
nnK&yRsslx9
jdN zHowh|=
fMN6~u5c+]+Sdr
HcY"yTsAit 
%)U4(;afE+
2~Hx:pp=X0Z+
+s[%~Y:|]k3mOk$Xi8gcn
6B8YvgQ2fS-k
=7fV/NJh2qcn
2bX7rP~":
t_pf:}7]1Re
`qJ"bU2xC~"9
4M4Oc`Ba=a
V`~?zG.aW=dTL
;9mG3~Xx4zq?^0Rf
tqJ9bE-yRg;t
fF#E}xBa5Z0dGo0t
mxEi"\q*\4R
,6      };      v-d2{
7~<9i L&B#
kernel32.dll
TerminateProcess
GetExitCodeProcess
GetVersionExA
VerifyVersionInfoA
CopyFileExA
GetConsoleMode
GetConsoleCP
VerLanguageNameA
GetDriveTypeW
FindFirstChangeNotificationW
FreeEnvironmentStringsW
RequestWakeupLatency
SetVolumeMountPointA
GetLongPathNameA
CopyFileW
TlsGetValue
GetConsoleCursorInfo
LocalHandle
SystemTimeToTzSpecificLocalTime
GetProcessShutdownParameters
MultiByteToWideChar
LocalUnlock
GetNamedPipeHandleStateW
BuildCommDCBAndTimeoutsW
GetProcAddress
GetModuleHandleA
GlobalAlloc
MoveFileA
GetCommandLineW
InterlockedDecrement
DeleteFileW
GetVolumePathNamesForVolumeNameW
GetPrivateProfileStringA
GetPrivateProfileIntA
GetProcessHeaps
CreateNamedPipeA
SetFileShortNameW
GetStartupInfoW
GetEnvironmentVariableA
GetCPInfoExA
GetWindowsDirectoryA
GetSystemWow64DirectoryA
GetLastError
WriteProfileSectionW
GetCalendarInfoA
SetLastError
GetExitCodeThread
WaitForDebugEvent
FindFirstFileA
ReadFileScatter
SetDefaultCommConfigA
GetNumberOfConsoleMouseButtons
GlobalWire
WritePrivateProfileSectionW
WriteProfileStringA
FindCloseChangeNotification
CreateActCtxA
InterlockedPopEntrySList
OutputDebugStringW
InterlockedExchange
SetConsoleTitleW
DefineDosDeviceW
LoadLibraryW
WritePrivateProfileStringW
WaitNamedPipeW
SetConsoleMode
HeapSetInformation
UnregisterWait
PeekConsoleInputA
FindFirstVolumeW
DeleteFileA
LoadModule
GetPrivateProfileSectionNamesW
EnumTimeFormatsA
SetLocalTime
FindNextFileA
FindFirstFileW
FreeEnvironmentStringsA
CreateSemaphoreW
OutputDebugStringA
CreateHardLinkW
RaiseException
GetSystemTime
UnlockFile
EnumCalendarInfoExA
MoveFileExA
GetVolumePathNamesForVolumeNameA
SetConsoleScreenBufferSize
SearchPathW
IsBadStringPtrW
GetAtomNameW
GetConsoleAliasExesLengthA
WriteConsoleInputA
LocalLock
SetCommState
EnumSystemLocalesA
GetNumaHighestNodeNumber
SetEndOfFile
ResetWriteWatch
SetUnhandledExceptionFilter
OpenSemaphoreA
GetLargestConsoleWindowSize
GetProfileStringA
ZombifyActCtx
EnumDateFormatsW
SetSystemTimeAdjustment
OpenMutexW
GetComputerNameA
HeapCompact
CommConfigDialogA
OpenMutexA
GetStringTypeA
SetSystemPowerState
FindResourceA
DeleteTimerQueueTimer
EnumResourceNamesW
CreateTimerQueueTimer
GetProcessTimes
RegisterWaitForSingleObject
IsBadReadPtr
GetCurrentProcessId
FatalAppExitW
GetFileAttributesW
lstrcpynW
DisconnectNamedPipe
FillConsoleOutputCharacterA
GetCompressedFileSizeA
GetFullPathNameA
WriteProfileStringW
SetInformationJobObject
GlobalAddAtomA
EnumDateFormatsA
TerminateJobObject
QueryDosDeviceW
LeaveCriticalSection
SetCurrentDirectoryA
SetFileShortNameA
GetBinaryTypeW
CloseHandle
GetNumberFormatA
OpenFileMappingA
EncodePointer
DecodePointer
IsProcessorFeaturePresent
TlsSetValue
GetCurrentThreadId
GetModuleHandleW
InterlockedIncrement
ExitProcess
HeapValidate
EnterCriticalSection
SetHandleCount
GetStdHandle
InitializeCriticalSectionAndSpinCount
GetFileType
DeleteCriticalSection
GetCurrentProcess
UnhandledExceptionFilter
IsDebuggerPresent
GetModuleFileNameW
QueryPerformanceCounter
GetTickCount
GetSystemTimeAsFileTime
GetEnvironmentStringsW
HeapCreate
WriteFile
GetCPInfo
IsValidCodePage
RtlUnwind
HeapAlloc
GetModuleFileNameA
HeapReAlloc
HeapQueryInformation
SetFilePointer
WideCharToMultiByte
WriteConsoleW
LCMapStringW
GetStringTypeW
FlushFileBuffers
SetStdHandle
CreateFileW
user32.dll
GetMenuItemID
GetCursorInfo
gdi32.dll
GetBitmapBits
Hatazuyi jubok yib. Tumajuso ninitofu lekixig vabisip. Wocodatepogovi musorojip yinipoxewibu kicaciruvi wafuwonaliy. Fawiturizorafo. Yimic. Mawexatujos. Xapokinotu hojarufamera xuliwipacipim ronihasejepodok miziv. Huramo hoz haruwirivomiy dazewitubag lapibob. Nigegotaruxu hanof sazagomu fedivihogicohaj. Bolelaju kaketikeluf. Sejexi. Mapowasijejuvep. Tuhohilozev gik febo vijemuwexe. Buzagevo fofeta peneh notopelac. Zevomeyaco yamax. Xogoguyayexe. Pacowonefise. Vixidup lefelaxosiriten sapawe zeropoviriro ronowebayap. Pigi febidip nigixe zicerono xez. Zuzixohamed rowumolo. Zimoy voburopuse bizixahayo. Xatawelafugope tuv welumelawev. Sufidezafeles. Zihebiba. Xuzamam xufam luya bujixuvexiled. Xolesefamudibe hihohagahayava. Nileyemumeb gegeku moxozebogukar jodacogoxu. Torunokemice. Jevujabebiw. Duroyi tinevoweme. Monenelovo xin. Debomupip duculepahe. Vice kiduyugukey gigaceyeden. Rafazikacax logejezajag fuzuco. Zugolikewoso. Kipo. Vewedobixiwif kabis fehi yamefeyo jicot. Sofaxipugaz xupasuzon wuzahud yaroja nolofilepe. Zimoledas dulovurefakomoj lilisezimimogay. Zajiros guxacawuyep kadaziy gusudok. Xefekipejemafaw tero. Hiwukogoji vibehaza lixuvewavi. Jevos ragajutisugo womixitutanoku sog. Zawudoy nasihideximu jucohemomaxus jayenof. Zet hagobasukobi pez. Soji jepasihuzine cadubiv biwabazebevuru. Dubohen doxec yuzevitazafuh relonudo. Pekefa vasedegexani. Zemasiyigipon fibukitigusicad yaxakore. Sixodifuzujoh. Relod tozokadenazunod lituroya cocibob. Vuloxagusowe vulukiwukemir fowekovusi kabidowesu ciciled. Panamiyo namizikosoyutav huti vib bajomawizivax. Xecewude yocegohimamidu kejefijuhute. Jir jijefidi ferul fex. Sip puhawilokepe yicaxayiwuw. Foyibogen todo. Xiwobuteyef. Toraya. Jokigacu zirinomucoda bojunuvikuvanis wakuvevoluk suyu. Lumepiyukozetiy hidid
Buto zamazezebav josuradasiyeke. Mococ. Muzoker higiluhumolujol fejof cab zarujuwukafozoc. Topupofarukuv tugihiyuzesazu rogeyotewuj nehucafeyotodok. Lubalifalumo sijuwik cutirire jifanifepi diwuje. Mezuz dawaketezoz. Mazeboyidamaz lezagenikecu pakusevi lupur wumimeg. Wosojib temimoxavaruseb nojamoduwufi pevimamugirulu buyasacowozok. Zewolutofupeh sohoxekorise jacatiyasiw yayinazokam lawup. Gevuyanal negizayonarob. Vexedasudecifik. Makohota yetopidiseti. Tavive yetuniso gohavifeli mamewute. Xumazafulofaxit lixubigecaku zikivozuromon. Wakivo. Bocebujoxi zizudaxipodis xurutigasiwo lazoyiyij. Razumiliyuru. Voyigizosumi nokovatoyu gopenuyoke. Jakiv bozuriz fayoyi. Kemayofux zuhu lum fuze vamuhurirug. Gadob sayubul. Nutovayiho namesituc hey. Som tinuf zatohun
11111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111
111111111
__FFFDDDD
____FFFDDDF
11111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111
Yzzzzzzzzzz
bbbbbbbbbbbbbbbbbbbb
sssssssss
gMMMMMMMg
MMMMMMMMM
bbbbbbbbbbbbbbbbb
F9!N$B%[!F-T#
}3@%T#8.M
<"W(<.S @#Z
A Y"C+Z!?-T
\N]$mXjOQBbYc[kKiZqP
El^nN[?]Y]OiYcPeXR>^]bZpJ
SOQh3;"Y"C O
MZk<@'M 4&P
}F`LiURI][WBa]

┌──(kali㉿kali)-[~/Downloads]
└─$ r2 -a 'x86' -b 32 out.bin
WARN: Relocs has not been applied. Please use `-e bin.relocs.apply=true` or `-e bin.cache=true` next time
[0x005c694e]> aaaa
INFO: Analyze all flags starting with sym. and entry0 (aa)
INFO: Analyze imports (af@@@i)
INFO: Analyze entrypoint (af@ entry0)
INFO: Analyze symbols (af@@@s)
INFO: Analyze all functions arguments/locals (afva@@@F)
INFO: Analyze function calls (aac)
INFO: Analyze len bytes of instructions for references (aar)
WARN: skipping 0 uninitialized 16384 bytes at 0x005def81
WARN: skipping 0 uninitialized 16384 bytes at 0x004c0ff2
WARN: skipping 0 uninitialized 16384 bytes at 0x004ccfe3
INFO: Finding and parsing C++ vtables (avrr)
INFO: Analyzing methods (af @@ method.*)
INFO: Recovering local variables (afva@@@F)
INFO: Type matching analysis for all functions (aaft)
INFO: Propagate noreturn information (aanr)
INFO: Scanning for strings constructed in code (/azs)
INFO: Finding function preludes (aap)
INFO: Enable anal.types.constraint for experimental type propagation
[0x005c694e]> agc
                                                                                           ┌────────────────────┐
                                                                                           │  entry0            │
                                                                                           └────────────────────┘
                                                                                                 v
                                                                                                 │
      ┌──────────────────────────────────────────────────────────────────────────────────────────│
      │                         ┌────────────────────────────────────────────────────────────────│
      │                         │                         ┌──────────────────────────────────────│
      │                         │                         │                         ┌────────────│
      │                         │                         │                         │            │────────────┐
      │                         │                         │                         │            │──────────────────────────────────────┐
      │                         │                         │                         │            │────────────────────────────────────────────────────────────────┐
      │                         │                         │                         │            └──────────────────────────────────────────────────────────────────────────────────────────┐
      │                         │                         │                         │                         │                         │                         │                         │               
┌────────────────────┐    ┌────────────────────┐    ┌────────────────────┐    ┌────────────────────┐    ┌────────────────────┐    ┌────────────────────┐    ┌────────────────────┐    ┌────────────────────┐
│  fcn.005c0fef      │    │  fcn.005cd487      │    │  fcn.005d150c      │    │  fcn.005be846      │    │  fcn.005bd436      │    │  unk.0x5d7068      │    │  fcn.005ca6b4      │    │  fcn.005d40fb      │
└────────────────────┘    └────────────────────┘    └────────────────────┘    └────────────────────┘    └────────────────────┘    └────────────────────┘    └────────────────────┘    └────────────────────┘
[0x005c694e]> pdf entry0
Do you want to print 398 lines? (y/N) y
            ;-- eip:
            ; DATA XREF from entry0 @ 0x5c6be2(r)
┌ 1123: entry0 (int32_t arg_8h);
│           ; arg int32_t arg_8h @ ebp+0x8
│           ; var uint32_t var_4h @ ebp-0x4
│           ; var int32_t var_8h @ ebp-0x8
│           ; var int32_t var_ch @ ebp-0xc
│           ; var uint32_t var_10h @ ebp-0x10
│           ; var uint32_t var_17h @ ebp-0x17
│           ; var int32_t var_1ch @ ebp-0x1c
│           ; var int32_t var_20h @ ebp-0x20
│           ; var int32_t var_24h @ ebp-0x24
│           ; var int32_t var_28h @ ebp-0x28
│           ; var int32_t var_2ch @ ebp-0x2c
│           ; var int32_t var_30h @ ebp-0x30
│           ; var int32_t var_34h @ ebp-0x34
│           ; var int32_t var_38h @ ebp-0x38
│           ; var int32_t var_3ch @ ebp-0x3c
│           ; var int32_t var_40h @ ebp-0x40
│           ; var int32_t var_44h @ ebp-0x44
│           ; var int32_t var_48h @ ebp-0x48
│           ; var int32_t var_4ch @ ebp-0x4c
│           ; var int32_t var_50h @ ebp-0x50
│           ; var int32_t var_54h @ ebp-0x54
│           ; var int32_t var_58h @ ebp-0x58
│           ; var int32_t var_5ch @ ebp-0x5c
│           ; var int32_t var_60h @ ebp-0x60
│           ; var int32_t var_64h @ ebp-0x64
│           ; var int32_t var_68h @ ebp-0x68
│           ; var int32_t var_6ch @ ebp-0x6c
│           ; var int32_t var_70h @ ebp-0x70
│           ; var int32_t var_74h @ ebp-0x74
│           ; var int32_t var_78h @ ebp-0x78
│           ; var int32_t var_3c0h @ ebp-0x3c0
│           ; var int32_t var_3c4h @ ebp-0x3c4
│           ; var int32_t var_3c8h @ ebp-0x3c8
│           ; var int32_t var_3cch @ ebp-0x3cc
│           ; var int32_t var_3d0h @ ebp-0x3d0
│           ; var int32_t var_3d4h @ ebp-0x3d4
│           ; var int32_t var_3d8h @ ebp-0x3d8
│           ; var int32_t var_3dch @ ebp-0x3dc
│           ; var int32_t var_3e0h @ ebp-0x3e0
│           ; var int32_t var_3e4h @ ebp-0x3e4
│           0x005c694e      55             push ebp
│           0x005c694f      89e5           mov ebp, esp
│           0x005c6951      81ece4030000   sub esp, 0x3e4
│           0x005c6957      53             push ebx
│           0x005c6958      56             push esi
│           0x005c6959      57             push edi
│           0x005c695a      c745e00400..   mov dword [var_20h], 4
│           0x005c6961      b818000000     mov eax, 0x18               ; 24
│           0x005c6966      b904000000     mov ecx, 4
│           0x005c696b      85c0           test eax, eax
│       ┌─< 0x005c696d      7d03           jge 0x5c6972
│       │   0x005c696f      83c003         add eax, 3
│       │   ; CODE XREF from entry0 @ 0x5c696d(x)
│       └─> 0x005c6972      c1f802         sar eax, 2
│           0x005c6975      8945d8         mov dword [var_28h], eax
│           0x005c6978      b82c000000     mov eax, 0x2c               ; ',' ; 44
│           0x005c697d      b904000000     mov ecx, 4
│           0x005c6982      85c0           test eax, eax
│       ┌─< 0x005c6984      7d03           jge 0x5c6989
│       │   0x005c6986      83c003         add eax, 3
│       │   ; CODE XREF from entry0 @ 0x5c6984(x)
│       └─> 0x005c6989      c1f802         sar eax, 2
│           0x005c698c      8945d4         mov dword [var_2ch], eax
│           0x005c698f      c745dc0500..   mov dword [var_24h], 5
│           0x005c6996      b82a000000     mov eax, 0x2a               ; '*' ; 42
│           0x005c699b      8b4dd8         mov ecx, dword [var_28h]
│           0x005c699e      99             cdq
│           0x005c699f      f7f9           idiv ecx
│           0x005c69a1      8945e4         mov dword [var_1ch], eax
│           0x005c69a4      8b45d4         mov eax, dword [var_2ch]
│           0x005c69a7      83e802         sub eax, 2
│           0x005c69aa      8945c8         mov dword [var_38h], eax
│           0x005c69ad      ff7508         push dword [arg_8h]         ; int32_t arg_8h
│           0x005c69b0      e83aa6ffff     call fcn.005c0fef
│           0x005c69b5      8d45d0         lea eax, [var_30h]
│           0x005c69b8      50             push eax                    ; int32_t arg_10h
│           0x005c69b9      8b45d4         mov eax, dword [var_2ch]
│           0x005c69bc      0345e4         add eax, dword [var_1ch]
│           0x005c69bf      83e80a         sub eax, 0xa
│           0x005c69c2      50             push eax                    ; int32_t arg_ch
│           0x005c69c3      6887d45c00     push fcn.005cd487           ; 0x5cd487 ; "U\x89\xe5\x81\xec\xe4" ; int32_t arg_8h
│           0x005c69c8      e8ba6a0000     call fcn.005cd487
│           0x005c69cd      83c410         add esp, 0x10
│           0x005c69d0      894590         mov dword [var_70h], eax
│           0x005c69d3      b830020000     mov eax, 0x230              ; 560
│           0x005c69d8      8b4ddc         mov ecx, dword [var_24h]
│           0x005c69db      99             cdq
│           0x005c69dc      f7f9           idiv ecx
│           0x005c69de      89c7           mov edi, eax
│           0x005c69e0      037dd0         add edi, dword [var_30h]
│           0x005c69e3      897db4         mov dword [var_4ch], edi
│           0x005c69e6      8b45d0         mov eax, dword [var_30h]
│           0x005c69e9      8945ac         mov dword [var_54h], eax
│           0x005c69ec      a1dc805d00     mov eax, dword [0x5d80dc]   ; [0x5d80dc:4]=6
│           0x005c69f1      03058c815d00   add eax, dword [0x5d818c]   ; [0x5d818c:4]=9
│           0x005c69f7      83e80f         sub eax, 0xf                ; 15
│           0x005c69fa      3905d0815d00   cmp dword [0x5d81d0], eax   ; [0x5d81d0:4]=0
│       ┌─< 0x005c6a00      0f84a2030000   je 0x5c6da8
│       │   0x005c6a06      8b3d5c865d00   mov edi, dword [0x5d865c]   ; [0x5d865c:4]=457
│       │   0x005c6a0c      b818000000     mov eax, 0x18               ; 24
│       │   0x005c6a11      8b0d44815d00   mov ecx, dword [0x5d8144]   ; [0x5d8144:4]=8
│       │   0x005c6a17      99             cdq
│       │   0x005c6a18      f7f9           idiv ecx
│       │   0x005c6a1a      29c7           sub edi, eax
│       │   0x005c6a1c      897db0         mov dword [var_50h], edi
│       │   0x005c6a1f      893da4635d00   mov dword [0x5d63a4], edi   ; [0x5d63a4:4]=0
│       │   0x005c6a25      8b45d0         mov eax, dword [var_30h]
│       │   0x005c6a28      8945a8         mov dword [var_58h], eax
│       │   0x005c6a2b      b818000000     mov eax, 0x18               ; 24
│       │   0x005c6a30      8b0d64815d00   mov ecx, dword [0x5d8164]   ; [0x5d8164:4]=8
│       │   0x005c6a36      99             cdq
│       │   0x005c6a37      f7f9           idiv ecx
│       │   0x005c6a39      8b7dac         mov edi, dword [var_54h]
│       │   0x005c6a3c      0fb73c47       movzx edi, word [edi + eax*2]
│       │   0x005c6a40      8b75d4         mov esi, dword [var_2ch]
│       │   0x005c6a43      83ee0a         sub esi, 0xa
│       │   0x005c6a46      29f7           sub edi, esi
│       │   0x005c6a48      897da4         mov dword [var_5ch], edi
│       │   0x005c6a4b      a1cc805d00     mov eax, dword [0x5d80cc]   ; [0x5d80cc:4]=0
│       │   0x005c6a50      05f8000000     add eax, 0xf8               ; 248
│       │   0x005c6a55      898540fcffff   mov dword [var_3c0h], eax
│       │   0x005c6a5b      8b4ddc         mov ecx, dword [var_24h]
│       │   0x005c6a5e      83c11d         add ecx, 0x1d               ; 29
│       │   0x005c6a61      89c8           mov eax, ecx
│       │   0x005c6a63      0345d8         add eax, dword [var_28h]
│       │   0x005c6a66      f765a4         mul dword [var_5ch]
│       │   0x005c6a69      89853cfcffff   mov dword [var_3c4h], eax
│       │   0x005c6a6f      8b8540fcffff   mov eax, dword [var_3c0h]
│       │   0x005c6a75      8b953cfcffff   mov edx, dword [var_3c4h]
│       │   0x005c6a7b      01d0           add eax, edx
│       │   0x005c6a7d      0345a8         add eax, dword [var_58h]
│       │   0x005c6a80      8945bc         mov dword [var_44h], eax
│       │   0x005c6a83      8b3d98805d00   mov edi, dword [0x5d8098]   ; [0x5d8098:4]=0
│       │   0x005c6a89      83c70b         add edi, 0xb                ; 11
│       │   0x005c6a8c      033dbc805d00   add edi, dword [0x5d80bc]   ; [0x5d80bc:4]=2
│       │   0x005c6a92      8b75d0         mov esi, dword [var_30h]
│       │   0x005c6a95      8b3cbe         mov edi, dword [esi + edi*4]
│       │   0x005c6a98      897dc4         mov dword [var_3ch], edi
│       │   0x005c6a9b      8b7de0         mov edi, dword [var_20h]
│       │   0x005c6a9e      4f             dec edi
│       │   0x005c6a9f      89c6           mov esi, eax
│       │   0x005c6aa1      8b3cbe         mov edi, dword [esi + edi*4]
│       │   0x005c6aa4      037dc4         add edi, dword [var_3ch]
│       │   0x005c6aa7      893d447d5d00   mov dword [0x5d7d44], edi   ; [0x5d7d44:4]=0
│       │   0x005c6aad      57             push edi
│       │   0x005c6aae      50             push eax
│       │   0x005c6aaf      b85a020000     mov eax, 0x25a              ; 602
│       │   0x005c6ab4      8b4de4         mov ecx, dword [var_1ch]
│       │   0x005c6ab7      99             cdq
│       │   0x005c6ab8      f7f9           idiv ecx
│       │   0x005c6aba      50             push eax                    ; int32_t arg_14h
│       │   0x005c6abb      8b3d9c805d00   mov edi, dword [0x5d809c]   ; [0x5d809c:4]=0
│       │   0x005c6ac1      81c78a000000   add edi, 0x8a               ; 138
│       │   0x005c6ac7      57             push edi                    ; int32_t arg_10h
│       │   0x005c6ac8      e83faa0000     call fcn.005d150c
│       │   0x005c6acd      a32c775d00     mov dword [0x5d772c], eax   ; [0x5d772c:4]=0
│       │   0x005c6ad2      8d45a0         lea eax, [var_60h]
│       │   0x005c6ad5      50             push eax
│       │   0x005c6ad6      a174815d00     mov eax, dword [0x5d8174]   ; [0x5d8174:4]=2
│       │   0x005c6adb      83c076         add eax, 0x76               ; 118
│       │   0x005c6ade      03057c815d00   add eax, dword [0x5d817c]   ; [0x5d817c:4]=7
│       │   0x005c6ae4      50             push eax
│       │   0x005c6ae5      8b45c8         mov eax, dword [var_38h]
│       │   0x005c6ae8      0345e4         add eax, dword [var_1ch]
│       │   0x005c6aeb      83e80c         sub eax, 0xc                ; 12
│       │   0x005c6aee      50             push eax                    ; int32_t arg_10h
│       │   0x005c6aef      e8527dffff     call fcn.005be846
│       │   0x005c6af4      8945b8         mov dword [var_48h], eax
│       │   0x005c6af7      a1c8805d00     mov eax, dword [0x5d80c8]   ; [0x5d80c8:4]=4
│       │   0x005c6afc      83c003         add eax, 3
│       │   0x005c6aff      030580815d00   add eax, dword [0x5d8180]   ; [0x5d8180:4]=8
│       │   0x005c6b05      50             push eax
│       │   0x005c6b06      b8d0020000     mov eax, 0x2d0              ; 720
│       │   0x005c6b0b      8b4ddc         mov ecx, dword [var_24h]
│       │   0x005c6b0e      99             cdq
│       │   0x005c6b0f      f7f9           idiv ecx
│       │   0x005c6b11      50             push eax
│       │   0x005c6b12      e81f69ffff     call fcn.005bd436
│       │   0x005c6b17      8b45b8         mov eax, dword [var_48h]
│       │   0x005c6b1a      0345c4         add eax, dword [var_3ch]
│       │   0x005c6b1d      8945cc         mov dword [var_34h], eax
│       │   0x005c6b20      8d458c         lea eax, [var_74h]
│       │   0x005c6b23      50             push eax
│       │   0x005c6b24      a130815d00     mov eax, dword [0x5d8130]   ; [0x5d8130:4]=1
│       │   0x005c6b29      83c03f         add eax, 0x3f               ; 63
│       │   0x005c6b2c      0305d0805d00   add eax, dword [0x5d80d0]   ; [0x5d80d0:4]=0
│       │   0x005c6b32      50             push eax
│       │   0x005c6b33      8b45b0         mov eax, dword [var_50h]
│       │   0x005c6b36      898538fcffff   mov dword [var_3c8h], eax
│       │   0x005c6b3c      b8bc020000     mov eax, 0x2bc              ; 700
│       │   0x005c6b41      8b0df4805d00   mov ecx, dword [0x5d80f4]   ; [0x5d80f4:4]=7
│       │   0x005c6b47      99             cdq
│       │   0x005c6b48      f7f9           idiv ecx
│       │   0x005c6b4a      898534fcffff   mov dword [var_3cch], eax
│       │   0x005c6b50      8b8538fcffff   mov eax, dword [var_3c8h]
│       │   0x005c6b56      8bbd34fcffff   mov edi, dword [var_3cch]
│       │   0x005c6b5c      f7a534fcffff   mul dword [var_3cch]
│       │   0x005c6b62      898530fcffff   mov dword [var_3d0h], eax
│       │   0x005c6b68      89c7           mov edi, eax
│       │   0x005c6b6a      50             push eax
│       │   0x005c6b6b      ff75cc         push dword [var_34h]
│       │   0x005c6b6e      ff1568705d00   call dword [0x5d7068]
│       │   0x005c6b74      894588         mov dword [var_78h], eax
│       │   0x005c6b77      a164815d00     mov eax, dword [0x5d8164]   ; [0x5d8164:4]=8
│       │   0x005c6b7c      83e806         sub eax, 6
│       │   0x005c6b7f      50             push eax                    ; int32_t arg_14h
│       │   0x005c6b80      8b45d8         mov eax, dword [var_28h]
│       │   0x005c6b83      83e806         sub eax, 6
│       │   0x005c6b86      50             push eax                    ; int32_t arg_10h
│       │   0x005c6b87      ff75cc         push dword [var_34h]        ; int32_t arg_ch
│       │   0x005c6b8a      a12c775d00     mov eax, dword [0x5d772c]   ; [0x5d772c:4]=0
│       │   0x005c6b8f      0305447d5d00   add eax, dword [0x5d7d44]   ; [0x5d7d44:4]=0
│       │   0x005c6b95      50             push eax                    ; int32_t arg_8h
│       │   0x005c6b96      e8193b0000     call fcn.005ca6b4
│       │   0x005c6b9b      8b45d8         mov eax, dword [var_28h]
│       │   0x005c6b9e      83e804         sub eax, 4
│       │   0x005c6ba1      50             push eax                    ; int32_t arg_14h
│       │   0x005c6ba2      8b45c8         mov eax, dword [var_38h]
│       │   0x005c6ba5      0345e4         add eax, dword [var_1ch]
│       │   0x005c6ba8      83e80f         sub eax, 0xf                ; 15
│       │   0x005c6bab      50             push eax                    ; int32_t arg_10h
│       │   0x005c6bac      ff75cc         push dword [var_34h]        ; int32_t arg_ch
│       │   0x005c6baf      a12c775d00     mov eax, dword [0x5d772c]   ; [0x5d772c:4]=0
│       │   0x005c6bb4      0305447d5d00   add eax, dword [0x5d7d44]   ; [0x5d7d44:4]=0
│       │   0x005c6bba      50             push eax                    ; int32_t arg_8h
│       │   0x005c6bbb      e8f43a0000     call fcn.005ca6b4
│       │   0x005c6bc0      ff75b8         push dword [var_48h]        ; int32_t arg_14h
│       │   0x005c6bc3      ff75b4         push dword [var_4ch]        ; int32_t arg_10h
│       │   0x005c6bc6      ff75a0         push dword [var_60h]        ; int32_t arg_ch
│       │   0x005c6bc9      ff75c4         push dword [var_3ch]        ; int32_t arg_8h
│       │   0x005c6bcc      e82ad50000     call fcn.005d40fb
│       │   0x005c6bd1      83c454         add esp, 0x54
│       │   0x005c6bd4      a160815d00     mov eax, dword [0x5d8160]   ; [0x5d8160:4]=3
│       │   0x005c6bd9      0305c8805d00   add eax, dword [0x5d80c8]   ; [0x5d80c8:4]=4
│       │   0x005c6bdf      8945f0         mov dword [var_10h], eax
│       │   0x005c6be2      8d054e695c00   lea eax, [entry0]           ; 0x5c694e ; "U\x89\xe5\x81\xec\xe4\x03"
│       │   0x005c6be8      8945f8         mov dword [var_8h], eax
│       │   0x005c6beb      8d7de9         lea edi, [var_17h]
│       │   0x005c6bee      8d35b8885d00   lea esi, [0x5d88b8]
│       │   0x005c6bf4      b907000000     mov ecx, 7
│       │   0x005c6bf9      f3a4           rep movsb byte es:[edi], byte [esi]
│       │   0x005c6bfb      8b45f0         mov eax, dword [var_10h]
│       │   0x005c6bfe      8b55e4         mov edx, dword [var_1ch]
│       │   0x005c6c01      83c20d         add edx, 0xd                ; 13
│       │   0x005c6c04      01d0           add eax, edx
│       │   0x005c6c06      8945c0         mov dword [var_40h], eax
│       │   0x005c6c09      a1a4815d00     mov eax, dword [0x5d81a4]   ; [0x5d81a4:4]=8
│       │   0x005c6c0e      83e808         sub eax, 8
│       │   0x005c6c11      8945f4         mov dword [var_ch], eax
│       │   ; CODE XREF from entry0 @ 0x5c6c33(x)
│      ┌──> 0x005c6c14      8b1d58815d00   mov ebx, dword [0x5d8158]   ; [0x5d8158:4]=5
│      ╎│   0x005c6c1a      83eb05         sub ebx, 5
│     ┌───< 0x005c6c1d      eb17           jmp 0x5c6c36
│     │╎│   ; CODE XREF from entry0 @ 0x5c6c39(x)
│    ┌────> 0x005c6c1f      8b45f4         mov eax, dword [var_ch]
│    ╎│╎│   0x005c6c22      01d8           add eax, ebx
│    ╎│╎│   0x005c6c24      8b55f8         mov edx, dword [var_8h]
│    ╎│╎│   0x005c6c27      8a0402         mov al, byte [edx + eax]
│    ╎│╎│   0x005c6c2a      3a441de9       cmp al, byte [ebp + ebx - 0x17]
│   ┌─────< 0x005c6c2e      7405           je 0x5c6c35
│   │╎│╎│   0x005c6c30      ff45f4         inc dword [var_ch]
│   │╎│└──< 0x005c6c33      ebdf           jmp 0x5c6c14
│   │╎│ │   ; CODE XREF from entry0 @ 0x5c6c2e(x)
│   └─────> 0x005c6c35      43             inc ebx
│    ╎│ │   ; CODE XREF from entry0 @ 0x5c6c1d(x)
│    ╎└───> 0x005c6c36      3b5df0         cmp ebx, dword [var_10h]
│    └────< 0x005c6c39      72e4           jb 0x5c6c1f
│       │   0x005c6c3b      8b45f4         mov eax, dword [var_ch]
│       │   0x005c6c3e      89c3           mov ebx, eax
│       │   0x005c6c40      035dc0         add ebx, dword [var_40h]
│       │   ; CODE XREF from entry0 @ 0x5c6cee(x)
│      ┌──> 0x005c6c43      8b45f8         mov eax, dword [var_8h]
│      ╎│   0x005c6c46      89da           mov edx, ebx
│      ╎│   0x005c6c48      2b55c0         sub edx, dword [var_40h]
│      ╎│   0x005c6c4b      8a0c18         mov cl, byte [eax + ebx]
│      ╎│   0x005c6c4e      880c10         mov byte [eax + edx], cl
│      ╎│   0x005c6c51      89c7           mov edi, eax
│      ╎│   0x005c6c53      8b75c8         mov esi, dword [var_38h]
│      ╎│   0x005c6c56      81c6ae000000   add esi, 0xae               ; 174
│      ╎│   0x005c6c5c      0375d4         add esi, dword [var_2ch]
│      ╎│   0x005c6c5f      b805000000     mov eax, 5
│      ╎│   0x005c6c64      8b4ddc         mov ecx, dword [var_24h]
│      ╎│   0x005c6c67      99             cdq
│      ╎│   0x005c6c68      f7f9           idiv ecx
│      ╎│   0x005c6c6a      89d9           mov ecx, ebx
│      ╎│   0x005c6c6c      01c1           add ecx, eax
│      ╎│   0x005c6c6e      0fb6140f       movzx edx, byte [edi + ecx]
│      ╎│   0x005c6c72      39d6           cmp esi, edx
│     ┌───< 0x005c6c74      7443           je 0x5c6cb9
│     │╎│   0x005c6c76      8b3550815d00   mov esi, dword [0x5d8150]   ; [0x5d8150:4]=8
│     │╎│   0x005c6c7c      03359c805d00   add esi, dword [0x5d809c]   ; [0x5d809c:4]=0
│     │╎│   0x005c6c82      83ee07         sub esi, 7
│     │╎│   0x005c6c85      89da           mov edx, ebx
│     │╎│   0x005c6c87      01f2           add edx, esi
│     │╎│   0x005c6c89      0fb61417       movzx edx, byte [edi + edx]
│     │╎│   0x005c6c8d      899528fcffff   mov dword [var_3d8h], edx
│     │╎│   0x005c6c93      b849020000     mov eax, 0x249              ; 585
│     │╎│   0x005c6c98      89852cfcffff   mov dword [var_3d4h], eax
│     │╎│   0x005c6c9e      8b0d60815d00   mov ecx, dword [0x5d8160]   ; [0x5d8160:4]=3
│     │╎│   0x005c6ca4      99             cdq
│     │╎│   0x005c6ca5      f7f9           idiv ecx
│     │╎│   0x005c6ca7      898524fcffff   mov dword [var_3dch], eax
│     │╎│   0x005c6cad      8bbd28fcffff   mov edi, dword [var_3d8h]
│     │╎│   0x005c6cb3      89c6           mov esi, eax
│     │╎│   0x005c6cb5      39c7           cmp edi, eax
│    ┌────< 0x005c6cb7      7517           jne 0x5c6cd0
│    ││╎│   ; CODE XREF from entry0 @ 0x5c6c74(x)
│    │└───> 0x005c6cb9      8b7df8         mov edi, dword [var_8h]
│    │ ╎│   0x005c6cbc      0fb6141f       movzx edx, byte [edi + ebx]
│    │ ╎│   0x005c6cc0      8b7de0         mov edi, dword [var_20h]
│    │ ╎│   0x005c6cc3      81c7c0000000   add edi, 0xc0               ; 192
│    │ ╎│   0x005c6cc9      037ddc         add edi, dword [var_24h]
│    │ ╎│   0x005c6ccc      39fa           cmp edx, edi
│    │┌───< 0x005c6cce      7423           je 0x5c6cf3
│    ││╎│   ; CODE XREF from entry0 @ 0x5c6cb7(x)
│    └────> 0x005c6cd0      8b45f8         mov eax, dword [var_8h]
│     │╎│   0x005c6cd3      898520fcffff   mov dword [var_3e0h], eax
│     │╎│   0x005c6cd9      8b45f4         mov eax, dword [var_ch]
│     │╎│   0x005c6cdc      f7e3           mul ebx
│     │╎│   0x005c6cde      89851cfcffff   mov dword [var_3e4h], eax
│     │╎│   0x005c6ce4      8b9520fcffff   mov edx, dword [var_3e0h]
│     │╎│   0x005c6cea      88041a         mov byte [edx + ebx], al
│     │╎│   0x005c6ced      43             inc ebx
│     │└──< 0x005c6cee      e950ffffff     jmp 0x5c6c43
│     │ │   ; CODE XREF from entry0 @ 0x5c6cce(x)
│     └───> 0x005c6cf3      43             inc ebx
│       │   0x005c6cf4      2b5dc0         sub ebx, dword [var_40h]
│       │   0x005c6cf7      a15c865d00     mov eax, dword [0x5d865c]   ; [0x5d865c:4]=457
│       │   0x005c6cfc      8945fc         mov dword [var_4h], eax
│      ┌──< 0x005c6cff      eb14           jmp 0x5c6d15
│      ││   ; CODE XREF from entry0 @ 0x5c6d2e(x)
│     ┌───> 0x005c6d01      8b45f8         mov eax, dword [var_8h]
│     ╎││   0x005c6d04      8b55fc         mov edx, dword [var_4h]
│     ╎││   0x005c6d07      8a14158884..   mov dl, byte [edx + 0x5d8488]
│     ╎││   0x005c6d0e      881418         mov byte [eax + ebx], dl
│     ╎││   0x005c6d11      43             inc ebx
│     ╎││   0x005c6d12      ff45fc         inc dword [var_4h]
│     ╎││   ; CODE XREF from entry0 @ 0x5c6cff(x)
│     ╎└──> 0x005c6d15      b8d3010000     mov eax, 0x1d3              ; 467
│     ╎ │   0x005c6d1a      8b15a4805d00   mov edx, dword [0x5d80a4]   ; [0x5d80a4:4]=6
│     ╎ │   0x005c6d20      0315b8805d00   add edx, dword [0x5d80b8]   ; [0x5d80b8:4]=0
│     ╎ │   0x005c6d26      83ea05         sub edx, 5
│     ╎ │   0x005c6d29      29d0           sub eax, edx
│     ╎ │   0x005c6d2b      3945fc         cmp dword [var_4h], eax
│     └───< 0x005c6d2e      72d1           jb 0x5c6d01
│       │   0x005c6d30      8b45cc         mov eax, dword [var_34h]
│       │   0x005c6d33      89459c         mov dword [var_64h], eax
│       │   0x005c6d36      89d8           mov eax, ebx
│       │   0x005c6d38      0345f8         add eax, dword [var_8h]
│       │   0x005c6d3b      894598         mov dword [var_68h], eax
│       │   0x005c6d3e      8b7df8         mov edi, dword [var_8h]
│       │   0x005c6d41      b8e9000000     mov eax, 0xe9               ; 233
│       │   0x005c6d46      8b0da8815d00   mov ecx, dword [0x5d81a8]   ; [0x5d81a8:4]=1
│       │   0x005c6d4c      99             cdq
│       │   0x005c6d4d      f7f9           idiv ecx
│       │   0x005c6d4f      89c2           mov edx, eax
│       │   0x005c6d51      88141f         mov byte [edi + ebx], dl
│       │   0x005c6d54      8b459c         mov eax, dword [var_64h]
│       │   0x005c6d57      8b55dc         mov edx, dword [var_24h]
│       │   0x005c6d5a      83c2f9         add edx, 0xfffffff9
│       │   0x005c6d5d      2b5598         sub edx, dword [var_68h]
│       │   0x005c6d60      01d0           add eax, edx
│       │   0x005c6d62      8b55e4         mov edx, dword [var_1ch]
│       │   0x005c6d65      83ea04         sub edx, 4
│       │   0x005c6d68      29d0           sub eax, edx
│       │   0x005c6d6a      894594         mov dword [var_6ch], eax
│       │   0x005c6d6d      8b7de4         mov edi, dword [var_1ch]
│       │   0x005c6d70      89fe           mov esi, edi
│       │   0x005c6d72      83ee07         sub esi, 7
│       │   0x005c6d75      8b55e0         mov edx, dword [var_20h]
│       │   0x005c6d78      01fa           add edx, edi
│       │   0x005c6d7a      89d7           mov edi, edx
│       │   0x005c6d7c      83ef0a         sub edi, 0xa
│       │   0x005c6d7f      89da           mov edx, ebx
│       │   0x005c6d81      01fa           add edx, edi
│       │   0x005c6d83      89d7           mov edi, edx
│       │   0x005c6d85      037df8         add edi, dword [var_8h]
│       │   0x005c6d88      89c2           mov edx, eax
│       │   0x005c6d8a      8914b7         mov dword [edi + esi*4], edx
│       │   0x005c6d8d      01fc           add esp, edi
│       │   0x005c6d8f      51             push ecx
│       │   0x005c6d90      318c44390d..   xor dword [esp + eax*2 - 0x10e7f2c7], ecx
│       │   0x005c6d97      07             pop es
│       │   0x005c6d98      bb5f8cd629     mov ebx, 0x29d68c5f
│       │   0x005c6d9d      5e             pop esi
│       │   0x005c6d9e      e504           in eax, 4
│       │   0x005c6da0      8151082b30..   adc dword [ecx + 8], 0xbeb3302b
│       │   0x005c6da7  ~   285f5e         sub byte [edi + 0x5e], bl
│       │   ; CODE XREF from entry0 @ 0x5c6a00(x)
│       └─> 0x005c6da8      5f             pop edi
│           0x005c6da9      5e             pop esi
│           0x005c6daa      5b             pop ebx
│           0x005c6dab      c9             leave
└           0x005c6dac      c20400         ret 4
..
[0x005c0fef]> s fcn.005cd487
[0x005cd487]> pdf
            ; CALL XREFS from entry0 @ 0x5c69c3(r), 0x5c69c8(x)
┌ 217: fcn.005cd487 (int32_t arg_8h, int32_t arg_ch, int32_t arg_10h);
│           ; arg int32_t arg_8h @ ebp+0x8
│           ; arg int32_t arg_ch @ ebp+0xc
│           ; arg int32_t arg_10h @ ebp+0x10
│           ; var int32_t var_4h @ ebp-0x4
│           ; var int32_t var_8h @ ebp-0x8
│           ; var int32_t var_ch @ ebp-0xc
│           ; var int32_t var_10h @ ebp-0x10
│           ; var int32_t var_14h @ ebp-0x14
│           0x005cd487      55             push ebp
│           0x005cd488      89e5           mov ebp, esp
│           0x005cd48a      81ece4000000   sub esp, 0xe4
│           0x005cd490      53             push ebx
│           0x005cd491      56             push esi
│           0x005cd492      57             push edi
│           0x005cd493      bb07000000     mov ebx, 7
│           0x005cd498      c745f80100..   mov dword [var_8h], 1
│           0x005cd49f      8b7d08         mov edi, dword [arg_8h]
│           0x005cd4a2      8b1530815d00   mov edx, dword [0x5d8130]   ; [0x5d8130:4]=1
│           0x005cd4a8      83c207         add edx, 7
│           0x005cd4ab      89d1           mov ecx, edx
│           0x005cd4ad      030dc4805d00   add ecx, dword [0x5d80c4]   ; [0x5d80c4:4]=8
│           0x005cd4b3      89fe           mov esi, edi
│           0x005cd4b5      d3ee           shr esi, cl
│           0x005cd4b7      8b0d14815d00   mov ecx, dword [0x5d8114]   ; [0x5d8114:4]=7
│           0x005cd4bd      83c109         add ecx, 9
│           0x005cd4c0      d3e6           shl esi, cl
│           ; CODE XREF from fcn.005cd487 @ 0x5cd54c(x)
│       ┌─> 0x005cd4c2      8975f4         mov dword [var_ch], esi
│       ╎   0x005cd4c5      8b0d48815d00   mov ecx, dword [0x5d8148]   ; [0x5d8148:4]=5
│       ╎   0x005cd4cb      83c10b         add ecx, 0xb                ; 11
│       ╎   0x005cd4ce      89f7           mov edi, esi
│       ╎   0x005cd4d0      d3ef           shr edi, cl
│       ╎   0x005cd4d2      b850000000     mov eax, 0x50               ; 'P' ; 80
│       ╎   0x005cd4d7      8b0db4805d00   mov ecx, dword [0x5d80b4]   ; [0x5d80b4:4]=5
│       ╎   0x005cd4dd      99             cdq
│       ╎   0x005cd4de      f7f9           idiv ecx
│       ╎   0x005cd4e0      89c1           mov ecx, eax
│       ╎   0x005cd4e2      d3e7           shl edi, cl
│       ╎   0x005cd4e4      39fe           cmp esi, edi
│      ┌──< 0x005cd4e6      7561           jne 0x5cd549
│      │╎   0x005cd4e8      89df           mov edi, ebx
│      │╎   0x005cd4ea      81c7465a0000   add edi, 0x5a46
│      │╎   0x005cd4f0      8b55f8         mov edx, dword [var_8h]
│      │╎   0x005cd4f3      4a             dec edx
│      │╎   0x005cd4f4      8b4df4         mov ecx, dword [var_ch]
│      │╎   0x005cd4f7      0fb71451       movzx edx, word [ecx + edx*2]
│      │╎   0x005cd4fb      39d7           cmp edi, edx
│     ┌───< 0x005cd4fd      754a           jne 0x5cd549
│     ││╎   0x005cd4ff      a1d8805d00     mov eax, dword [0x5d80d8]   ; [0x5d80d8:4]=6
│     ││╎   0x005cd504      83c036         add eax, 0x36               ; 54
│     ││╎   0x005cd507      01f0           add eax, esi
│     ││╎   0x005cd509      8945ec         mov dword [var_14h], eax
│     ││╎   0x005cd50c      89df           mov edi, ebx
│     ││╎   0x005cd50e      83ef07         sub edi, 7
│     ││╎   0x005cd511      89c2           mov edx, eax
│     ││╎   0x005cd513      8b3cba         mov edi, dword [edx + edi*4]
│     ││╎   0x005cd516      01f7           add edi, esi
│     ││╎   0x005cd518      897dfc         mov dword [var_4h], edi
│     ││╎   0x005cd51b      897df0         mov dword [var_10h], edi
│     ││╎   0x005cd51e      8b4508         mov eax, dword [arg_8h]
│     ││╎   0x005cd521      39c7           cmp edi, eax
│    ┌────< 0x005cd523      7724           ja 0x5cd549
│    │││╎   0x005cd525      89df           mov edi, ebx
│    │││╎   0x005cd527      83ef07         sub edi, 7
│    │││╎   0x005cd52a      8b55f0         mov edx, dword [var_10h]
│    │││╎   0x005cd52d      8b3cba         mov edi, dword [edx + edi*4]
│    │││╎   0x005cd530      8b55f8         mov edx, dword [var_8h]
│    │││╎   0x005cd533      81c2f7ff0000   add edx, 0xfff7
│    │││╎   0x005cd539      01da           add edx, ebx
│    │││╎   0x005cd53b      21d7           and edi, edx
│    │││╎   0x005cd53d      b830e50100     mov eax, 0x1e530
│    │││╎   0x005cd542      99             cdq
│    │││╎   0x005cd543      f7fb           idiv ebx
│    │││╎   0x005cd545      39c7           cmp edi, eax
│   ┌─────< 0x005cd547      7408           je 0x5cd551
│   ││││╎   ; CODE XREFS from fcn.005cd487 @ 0x5cd4e6(x), 0x5cd4fd(x), 0x5cd523(x)
│   │└└└──> 0x005cd549      2b750c         sub esi, dword [arg_ch]
│   │   └─< 0x005cd54c      e971ffffff     jmp 0x5cd4c2
│   │       ; CODE XREF from fcn.005cd487 @ 0x5cd547(x)
│   └─────> 0x005cd551      8b4510         mov eax, dword [arg_10h]
│           0x005cd554      8b55fc         mov edx, dword [var_4h]
│           0x005cd557      8910           mov dword [eax], edx
│           0x005cd559      89f0           mov eax, esi
│           0x005cd55b      5f             pop edi
│           0x005cd55c      5e             pop esi
│           0x005cd55d      5b             pop ebx
│           0x005cd55e      c9             leave
└           0x005cd55f      c3             ret
[0x005cd487]> s fcn.005d150c
[0x005d150c]> pdf
            ; CALL XREF from entry0 @ 0x5c6ac8(x)
┌ 138: fcn.005d150c (int32_t arg_10h, int32_t arg_14h);
│           ; arg int32_t arg_10h @ ebp+0x10
│           ; arg int32_t arg_14h @ ebp+0x14
│           ; var int32_t var_4h @ ebp-0x4
│           ; var int32_t var_8h @ ebp-0x8
│           ; var int32_t var_ch @ ebp-0xc
│           ; var int32_t var_10h @ ebp-0x10
│           ; var int32_t var_14h @ ebp-0x14
│           0x005d150c      55             push ebp
│           0x005d150d      89e5           mov ebp, esp
│           0x005d150f      83ec14         sub esp, 0x14
│           0x005d1512      53             push ebx
│           0x005d1513      56             push esi
│           0x005d1514      57             push edi
│           0x005d1515      bb04000000     mov ebx, 4
│           0x005d151a      b81c000000     mov eax, 0x1c               ; 28
│           0x005d151f      b904000000     mov ecx, 4
│           0x005d1524      85c0           test eax, eax
│       ┌─< 0x005d1526      7d03           jge 0x5d152b
│       │   0x005d1528      83c003         add eax, 3
│       │   ; CODE XREF from fcn.005d150c @ 0x5d1526(x)
│       └─> 0x005d152b      c1f802         sar eax, 2
│           0x005d152e      8945f0         mov dword [var_10h], eax
│           0x005d1531      c745fc0a00..   mov dword [var_4h], 0xa
│           0x005d1538      b828000000     mov eax, 0x28               ; '(' ; 40
│           0x005d153d      b904000000     mov ecx, 4
│           0x005d1542      85c0           test eax, eax
│       ┌─< 0x005d1544      7d03           jge 0x5d1549
│       │   0x005d1546      83c003         add eax, 3
│       │   ; CODE XREF from fcn.005d150c @ 0x5d1544(x)
│       └─> 0x005d1549      c1f802         sar eax, 2
│           0x005d154c      8945f8         mov dword [var_8h], eax
│           0x005d154f      c745ec0400..   mov dword [var_14h], 4
│           0x005d1556      8b3d8c815d00   mov edi, dword [0x5d818c]   ; [0x5d818c:4]=9
│           0x005d155c      83ef05         sub edi, 5
│           0x005d155f      8b5510         mov edx, dword [arg_10h]
│           0x005d1562      8b34ba         mov esi, dword [edx + edi*4]
│           ; CODE XREF from fcn.005d150c @ 0x5d1578(x)
│       ┌─> 0x005d1565      4e             dec esi
│       ╎   0x005d1566      8b45f8         mov eax, dword [var_8h]
│       ╎   0x005d1569      0345fc         add eax, dword [var_4h]
│       ╎   0x005d156c      83e814         sub eax, 0x14               ; 20
│       ╎   0x005d156f      8b5514         mov edx, dword [arg_14h]
│       ╎   0x005d1572      0fb61432       movzx edx, byte [edx + esi]
│       ╎   0x005d1576      39d0           cmp eax, edx
│       └─< 0x005d1578      74eb           je 0x5d1565
│           0x005d157a      a1b8805d00     mov eax, dword [0x5d80b8]   ; [0x5d80b8:4]=0
│           0x005d157f      40             inc eax
│           0x005d1580      0305f8805d00   add eax, dword [0x5d80f8]   ; [0x5d80f8:4]=3
│           0x005d1586      29c6           sub esi, eax
│           0x005d1588      8b4514         mov eax, dword [arg_14h]
│           0x005d158b      8b0430         mov eax, dword [eax + esi]
│           0x005d158e      8945f4         mov dword [var_ch], eax
│           0x005d1591      5f             pop edi
│           0x005d1592      5e             pop esi
│           0x005d1593      5b             pop ebx
│           0x005d1594      c9             leave
└           0x005d1595      c3             ret
[0x005d150c]> s fcn.005be846
[0x005be846]> pdf
            ; CALL XREF from entry0 @ 0x5c6aef(x)
┌ 304: fcn.005be846 (int32_t arg_10h);
│           ; arg int32_t arg_10h @ ebp+0x10
│           ; var int32_t var_69h @ ebp-0x69
│           ; var int32_t var_6bh @ ebp-0x6b
│           ; var signed int var_70h @ ebp-0x70
│           ; var int32_t var_74h @ ebp-0x74
│           ; var int32_t var_75h @ ebp-0x75
│           ; var int32_t var_7ch @ ebp-0x7c
│           ; var int32_t var_80h @ ebp-0x80
│           ; var int32_t var_84h @ ebp-0x84
│           ; var int32_t var_88h @ ebp-0x88
│           0x005be846      55             push ebp
│           0x005be847      89e5           mov ebp, esp
│           0x005be849      81ec88000000   sub esp, 0x88
│           0x005be84f      53             push ebx
│           0x005be850      56             push esi
│           0x005be851      57             push edi
│           0x005be852      bb0c000000     mov ebx, 0xc                ; 12
│           0x005be857      c745840900..   mov dword [var_7ch], 9
│           0x005be85e      c745800700..   mov dword [var_80h], 7
│           0x005be865      c745900100..   mov dword [var_70h], 1
│           0x005be86c      c7857cffff..   mov dword [var_84h], 0xe    ; 14
│           0x005be876      c78578ffff..   mov dword [var_88h], 9
│           0x005be880      a12c775d00     mov eax, dword [0x5d772c]   ; [0x5d772c:4]=0
│           0x005be885      8b15a4635d00   mov edx, dword [0x5d63a4]   ; [0x5d63a4:4]=0
│           0x005be88b      0315447d5d00   add edx, dword [0x5d7d44]   ; [0x5d7d44:4]=0
│           0x005be891      01d0           add eax, edx
│           0x005be893      89458c         mov dword [var_74h], eax
│           0x005be896      a1b0805d00     mov eax, dword [0x5d80b0]   ; [0x5d80b0:4]=7
│           0x005be89b      030598815d00   add eax, dword [0x5d8198]   ; [0x5d8198:4]=2
│           0x005be8a1      89c6           mov esi, eax
│           0x005be8a3      83ee09         sub esi, 9
│       ┌─< 0x005be8a6      eb14           jmp 0x5be8bc
│       │   ; CODE XREF from fcn.005be846 @ 0x5be8c3(x)
│      ┌──> 0x005be8a8      8b458c         mov eax, dword [var_74h]
│      ╎│   0x005be8ab      0fb60430       movzx eax, byte [eax + esi]
│      ╎│   0x005be8af      29f0           sub eax, esi
│      ╎│   0x005be8b1      6b55902e       imul edx, dword [var_70h], 0x2e
│      ╎│   0x005be8b5      29d0           sub eax, edx
│      ╎│   0x005be8b7      88443597       mov byte [ebp + esi - 0x69], al
│      ╎│   0x005be8bb      46             inc esi
│      ╎│   ; CODE XREF from fcn.005be846 @ 0x5be8a6(x)
│      ╎└─> 0x005be8bc      89d8           mov eax, ebx
│      ╎    0x005be8be      83c044         add eax, 0x44               ; 68
│      ╎    0x005be8c1      39c6           cmp esi, eax
│      └──< 0x005be8c3      72e3           jb 0x5be8a8
│           0x005be8c5      8b4584         mov eax, dword [var_7ch]
│           0x005be8c8      83c02c         add eax, 0x2c               ; 44
│           0x005be8cb      01d8           add eax, ebx
│           0x005be8cd      8b740597       mov esi, dword [ebp + eax - 0x69]
│           0x005be8d1      a1bc805d00     mov eax, dword [0x5d80bc]   ; [0x5d80bc:4]=2
│           0x005be8d6      8a440595       mov al, byte [ebp + eax - 0x6b]
│           0x005be8da      88458b         mov byte [var_75h], al
│           0x005be8dd      0fb6458b       movzx eax, byte [var_75h]
│           0x005be8e1      8b3d20815d00   mov edi, dword [0x5d8120]   ; [0x5d8120:4]=1
│           0x005be8e7      c1e708         shl edi, 8
│           0x005be8ea      89c2           mov edx, eax
│           0x005be8ec      0fafd7         imul edx, edi
│           0x005be8ef      89d7           mov edi, edx
│           0x005be8f1      01c7           add edi, eax
│           0x005be8f3      8b1560815d00   mov edx, dword [0x5d8160]   ; [0x5d8160:4]=3
│           0x005be8f9      81c2fdffff00   add edx, 0xfffffd
│           0x005be8ff      89c1           mov ecx, eax
│           0x005be901      0fafca         imul ecx, edx
│           0x005be904      01cf           add edi, ecx
│           0x005be906      8b5590         mov edx, dword [var_70h]
│           0x005be909      81c2ffff0000   add edx, 0xffff
│           0x005be90f      89c1           mov ecx, eax
│           0x005be911      0fafca         imul ecx, edx
│           0x005be914      89fb           mov ebx, edi
│           0x005be916      01cb           add ebx, ecx
│           0x005be918      b800010000     mov eax, 0x100              ; 256
│           0x005be91d      8b0de0805d00   mov ecx, dword [0x5d80e0]   ; [0x5d80e0:4]=4
│           0x005be923      99             cdq
│           0x005be924      f7f9           idiv ecx
│           0x005be926      0fb6540597     movzx edx, byte [ebp + eax - 0x69]
│           0x005be92b      0fb64d8b       movzx ecx, byte [var_75h]
│           0x005be92f      89d7           mov edi, edx
│           0x005be931      31cf           xor edi, ecx
│           0x005be933      89fa           mov edx, edi
│           0x005be935      881598885d00   mov byte [0x5d8898], dl     ; [0x5d8898:1]=0
│           0x005be93b      31de           xor esi, ebx
│           0x005be93d      8b857cffffff   mov eax, dword [var_84h]
│           0x005be943      83c030         add eax, 0x30               ; 48
│           0x005be946      034580         add eax, dword [var_80h]
│           0x005be949      0fb6440597     movzx eax, byte [ebp + eax - 0x69]
│           0x005be94e      0fb6558b       movzx edx, byte [var_75h]
│           0x005be952      31d0           xor eax, edx
│           0x005be954      a2d87b5d00     mov byte [0x5d7bd8], al     ; [0x5d7bd8:1]=0
│           0x005be959      8b7d10         mov edi, dword [arg_10h]
│           0x005be95c      b87f020000     mov eax, 0x27f              ; 639
│           0x005be961      8b4d84         mov ecx, dword [var_7ch]
│           0x005be964      99             cdq
│           0x005be965      f7f9           idiv ecx
│           0x005be967      8b540597       mov edx, dword [ebp + eax - 0x69]
│           0x005be96b      31da           xor edx, ebx
│           0x005be96d      8917           mov dword [edi], edx
│           0x005be96f      89f0           mov eax, esi
│           0x005be971      5f             pop edi
│           0x005be972      5e             pop esi
│           0x005be973      5b             pop ebx
│           0x005be974      c9             leave
└           0x005be975      c3             ret
[0x005be846]> s fcn.005bd436
[0x005bd436]> pdf
            ; CALL XREF from entry0 @ 0x5c6b12(x)
┌ 155: fcn.005bd436 ();
│           ; var signed int var_4h @ ebp-0x4
│           ; var int32_t var_8h @ ebp-0x8
│           ; var int32_t var_ch @ ebp-0xc
│           ; var uint32_t var_10h @ ebp-0x10
│           ; var int32_t var_14h @ ebp-0x14
│           0x005bd436      55             push ebp
│           0x005bd437      89e5           mov ebp, esp
│           0x005bd439      83ec14         sub esp, 0x14
│           0x005bd43c      53             push ebx
│           0x005bd43d      56             push esi
│           0x005bd43e      c745fc0800..   mov dword [var_4h], 8
│           0x005bd445      b810000000     mov eax, 0x10               ; 16
│           0x005bd44a      b908000000     mov ecx, 8
│           0x005bd44f      85c0           test eax, eax
│       ┌─< 0x005bd451      7d03           jge 0x5bd456
│       │   0x005bd453      83c007         add eax, 7
│       │   ; CODE XREF from fcn.005bd436 @ 0x5bd451(x)
│       └─> 0x005bd456      c1f803         sar eax, 3
│           0x005bd459      8945f8         mov dword [var_8h], eax
│           0x005bd45c      31db           xor ebx, ebx
│           0x005bd45e      89de           mov esi, ebx
│       ┌─< 0x005bd460      eb31           jmp 0x5bd493
│       │   ; CODE XREF from fcn.005bd436 @ 0x5bd49c(x)
│      ┌──> 0x005bd462      8b45f8         mov eax, dword [var_8h]
│      ╎│   0x005bd465      0345fc         add eax, dword [var_4h]
│      ╎│   0x005bd468      83e80a         sub eax, 0xa
│      ╎│   0x005bd46b      8945f0         mov dword [var_10h], eax
│     ┌───< 0x005bd46e      eb0d           jmp 0x5bd47d
│     │╎│   ; CODE XREF from fcn.005bd436 @ 0x5bd490(x)
│    ┌────> 0x005bd470      89f0           mov eax, esi
│    ╎│╎│   0x005bd472      f765f0         mul dword [var_10h]
│    ╎│╎│   0x005bd475      8945ec         mov dword [var_14h], eax
│    ╎│╎│   0x005bd478      01c3           add ebx, eax
│    ╎│╎│   0x005bd47a      ff45f0         inc dword [var_10h]
│    ╎│╎│   ; CODE XREF from fcn.005bd436 @ 0x5bd46e(x)
│    ╎└───> 0x005bd47d      a124815d00     mov eax, dword [0x5d8124]   ; [0x5d8124:4]=9
│    ╎ ╎│   0x005bd482      05db030000     add eax, 0x3db              ; 987
│    ╎ ╎│   0x005bd487      0305ec805d00   add eax, dword [0x5d80ec]   ; [0x5d80ec:4]=4
│    ╎ ╎│   0x005bd48d      3945f0         cmp dword [var_10h], eax
│    └────< 0x005bd490      72de           jb 0x5bd470
│      ╎│   0x005bd492      46             inc esi
│      ╎│   ; CODE XREF from fcn.005bd436 @ 0x5bd460(x)
│      ╎└─> 0x005bd493      6945fcd430..   imul eax, dword [var_4h], 0x30d4
│      ╎    0x005bd49a      39c6           cmp esi, eax
│      └──< 0x005bd49c      72c4           jb 0x5bd462
│           0x005bd49e      8d45f4         lea eax, [var_ch]
│           0x005bd4a1      50             push eax
│           0x005bd4a2      a188815d00     mov eax, dword [0x5d8188]   ; [0x5d8188:4]=8
│           0x005bd4a7      030598805d00   add eax, dword [0x5d8098]   ; [0x5d8098:4]=0
│           0x005bd4ad      83e808         sub eax, 8
│           0x005bd4b0      50             push eax
│           0x005bd4b1      8b45fc         mov eax, dword [var_4h]
│           0x005bd4b4      83e808         sub eax, 8
│           0x005bd4b7      50             push eax
│           0x005bd4b8      688b795c00     push fcn.005c798b           ; 0x5c798b ; "U\x89\xe5\x83\xec,SVW\xbe\x0e"
│           0x005bd4bd      50             push eax
│           0x005bd4be      a170815d00     mov eax, dword [0x5d8170]   ; [0x5d8170:4]=2
│           0x005bd4c3      83e802         sub eax, 2
│           0x005bd4c6      50             push eax
│           0x005bd4c7      ff15c87b5d00   call dword [fcn.005d7bc8]   ; 0x5d7bc8
│           0x005bd4cd      5e             pop esi
│           0x005bd4ce      5b             pop ebx
│           0x005bd4cf      c9             leave
└           0x005bd4d0      c3             ret
[0x005bd436]> s fcn.005ca6b4
[0x005ca6b4]> pdf
            ; CALL XREFS from entry0 @ 0x5c6b96(x), 0x5c6bbb(x)
┌ 139: fcn.005ca6b4 (int32_t arg_8h, int32_t arg_ch, int32_t arg_10h, int32_t arg_14h);
│           ; arg int32_t arg_8h @ ebp+0x8
│           ; arg int32_t arg_ch @ ebp+0xc
│           ; arg int32_t arg_10h @ ebp+0x10
│           ; arg int32_t arg_14h @ ebp+0x14
│           ; var int32_t var_4h @ ebp-0x4
│           ; var int32_t var_5h @ ebp-0x5
│           ; var int32_t var_ch @ ebp-0xc
│           ; var int32_t var_10h @ ebp-0x10
│           ; var int32_t var_14h @ ebp-0x14
│           ; var int32_t var_18h @ ebp-0x18
│           ; var int32_t var_1ch @ ebp-0x1c
│           0x005ca6b4      55             push ebp
│           0x005ca6b5      89e5           mov ebp, esp
│           0x005ca6b7      83ec1c         sub esp, 0x1c
│           0x005ca6ba      53             push ebx
│           0x005ca6bb      56             push esi
│           0x005ca6bc      bb09000000     mov ebx, 9
│           0x005ca6c1      b848000000     mov eax, 0x48               ; 'H' ; 72
│           0x005ca6c6      b909000000     mov ecx, 9
│           0x005ca6cb      ba398ee338     mov edx, 0x38e38e39
│           0x005ca6d0      51             push ecx
│           0x005ca6d1      89c1           mov ecx, eax
│           0x005ca6d3      f7ea           imul edx
│           0x005ca6d5      d1fa           sar edx, 1
│           0x005ca6d7      c1f91f         sar ecx, 0x1f
│           0x005ca6da      29ca           sub edx, ecx
│           0x005ca6dc      89d0           mov eax, edx
│           0x005ca6de      59             pop ecx
│           0x005ca6df      8945f4         mov dword [var_ch], eax
│           0x005ca6e2      c745f00700..   mov dword [var_10h], 7
│           0x005ca6e9      c745fc0b00..   mov dword [var_4h], 0xb     ; 11
│           0x005ca6f0      8b7510         mov esi, dword [arg_10h]
│           ; CODE XREF from fcn.005ca6b4 @ 0x5ca739(x)
│       ┌─> 0x005ca6f3      8b4508         mov eax, dword [arg_8h]
│       ╎   0x005ca6f6      8a0430         mov al, byte [eax + esi]
│       ╎   0x005ca6f9      8845fb         mov byte [var_5h], al
│       ╎   0x005ca6fc      b83a030000     mov eax, 0x33a              ; 826
│       ╎   0x005ca701      8b0d0c815d00   mov ecx, dword [0x5d810c]   ; [0x5d810c:4]=2
│       ╎   0x005ca707      99             cdq
│       ╎   0x005ca708      f7f9           idiv ecx
│       ╎   0x005ca70a      8945ec         mov dword [var_14h], eax
│       ╎   0x005ca70d      8b45fc         mov eax, dword [var_4h]
│       ╎   0x005ca710      8d8403d303..   lea eax, [ebx + eax + 0x3d3]
│       ╎   0x005ca717      8945e8         mov dword [var_18h], eax
│       ╎   0x005ca71a      a19c805d00     mov eax, dword [0x5d809c]   ; [0x5d809c:4]=0
│       ╎   0x005ca71f      0547010000     add eax, 0x147              ; 327
│       ╎   0x005ca724      8945e4         mov dword [var_1ch], eax
│       ╎   0x005ca727      8b450c         mov eax, dword [arg_ch]
│       ╎   0x005ca72a      8a55fb         mov dl, byte [var_5h]
│       ╎   0x005ca72d      881430         mov byte [eax + esi], dl
│       ╎   0x005ca730      037514         add esi, dword [arg_14h]
│       ╎   0x005ca733      3935a4635d00   cmp dword [0x5d63a4], esi   ; [0x5d63a4:4]=0
│       └─< 0x005ca739      77b8           ja 0x5ca6f3
│           0x005ca73b      5e             pop esi
│           0x005ca73c      5b             pop ebx
│           0x005ca73d      c9             leave
└           0x005ca73e      c3             ret
[0x005ca6b4]> s 0x005c694e
[0x005c694e]> agf
[0x005c694e]>  # entry0 (int32_t arg_8h);

                                                                       ┌────────────────────────────────┐
                                                                       │  0x5c694e                      │
                                                                       │   ;-- eip:                     │
                                                                       │ 1123: entry0 (int32_t arg_8h); │
                                                                       │ rg: 0 (vars 0, args 0)         │
                                                                       │ bp: 40 (vars 39, args 1)       │
                                                                       │ sp: 0 (vars 0, args 0)         │
                                                                       │ push ebp                       │
                                                                       │ mov ebp, esp                   │
                                                                       │ sub esp, 0x3e4                 │
                                                                       │ push ebx                       │
                                                                       │ push esi                       │
                                                                       │ push edi                       │
                                                                       │ mov dword [var_20h], 4         │
                                                                       │ ; 24                           │
                                                                       │ mov eax, 0x18                  │
                                                                       │ mov ecx, 4                     │
                                                                       │ test eax, eax                  │
                                                                       │ jge 0x5c6972                   │
                                                                       └────────────────────────────────┘
                                                                               f t
                                                                               │ │
                                                                               │ └──────────────┐
                                                                          ┌────┘                │
                                                                          │                     │
                                                                      ┌────────────────────┐    │
                                                                      │  0x5c696f          │    │
                                                                      │ add eax, 3         │    │
                                                                      └────────────────────┘    │
                                                                          v                     │
                                                                          │                     │
                                                                          │                     │
                                                                          │ ┌───────────────────┘
                                                                          │ │
                                                                    ┌─────────────────────────────┐
                                                                    │  0x5c6972                   │
                                                                    │ sar eax, 2                  │
                                                                    │ mov dword [var_28h], eax    │
                                                                    │ ; ','                       │
                                                                    │ ; 44                        │
                                                                    │ mov eax, 0x2c               │
                                                                    │ mov ecx, 4                  │
                                                                    │ test eax, eax               │
                                                                    │ jge 0x5c6989                │
                                                                    └─────────────────────────────┘
                                                                            f t
                                                                            │ │
                                                                            │ └─────────────────┐
                                                               ┌────────────┘                   │
                                                               │                                │
                                                           ┌────────────────────┐               │
                                                           │  0x5c6986          │               │
                                                           │ add eax, 3         │               │
                                                           └────────────────────┘               │
                                                               v                                │
                                                               │                                │
                                                            ┌──┘                                │
                                                            │ ┌─────────────────────────────────┘
                                                            │ │
                                                      ┌──────────────────────────────┐
                                                      │  0x5c6989                    │
                                                      │ sar eax, 2                   │
                                                      │ mov dword [var_2ch], eax     │
                                                      │ mov dword [var_24h], 5       │
                                                      │ ; '*'                        │
                                                      │ ; 42                         │
                                                      │ mov eax, 0x2a                │
                                                      │ mov ecx, dword [var_28h]     │
                                                      │ cdq                          │
                                                      │ idiv ecx                     │
                                                      │ mov dword [var_1ch], eax     │
                                                      │ mov eax, dword [var_2ch]     │
                                                      │ sub eax, 2                   │
                                                      │ mov dword [var_38h], eax     │
                                                      │ push dword [arg_8h]          │
                                                      │ call 0x5c0fef;[oa]           │
                                                      │ lea eax, [var_30h]           │
                                                      │ push eax                     │
                                                      │ mov eax, dword [var_2ch]     │
                                                      │ add eax, dword [var_1ch]     │
                                                      │ sub eax, 0xa                 │
                                                      │ push eax                     │
                                                      │ push 0x5cd487                │
                                                      │ call 0x5cd487;[ob]           │
                                                      │ add esp, 0x10                │
                                                      │ mov dword [var_70h], eax     │
                                                      │ ; 560                        │
                                                      │ mov eax, 0x230               │
                                                      │ mov ecx, dword [var_24h]     │
                                                      │ cdq                          │
                                                      │ idiv ecx                     │
                                                      │ mov edi, eax                 │
                                                      │ add edi, dword [var_30h]     │
                                                      │ mov dword [var_4ch], edi     │
                                                      │ mov eax, dword [var_30h]     │
                                                      │ mov dword [var_54h], eax     │
                                                      │ ; [0x5d80dc:4]=6             │
                                                      │ mov eax, dword [0x5d80dc]    │
                                                      │ ; [0x5d818c:4]=9             │
                                                      │ add eax, dword [0x5d818c]    │
                                                      │ ; 15                         │
                                                      │ sub eax, 0xf                 │
                                                      │ ; [0x5d81d0:4]=0             │
                                                      │ cmp dword [0x5d81d0], eax    │
                                                      │ je 0x5c6da8                  │
                                                      └──────────────────────────────┘
                                                              f t
                                                              │ │
                                                              │ └─────────────────────────────┐
                      ┌───────────────────────────────────────┘                               │
                      │                                                                       │
                  ┌────────────────────────────────────────┐                              ┌────────────────────┐
                  │  0x5c6a06                              │                              │  0x5c6da8          │
                  │ ; [0x5d865c:4]=457                     │                              │ pop edi            │
                  │ mov edi, dword [0x5d865c]              │                              │ pop esi            │
                  │ ; 24                                   │                              └────────────────────┘
                  │ mov eax, 0x18                          │                                  v
                  │ ; [0x5d8144:4]=8                       │                                  │
                  │ mov ecx, dword [0x5d8144]              │                                  │
                  │ cdq                                    │                                  │
                  │ idiv ecx                               │                                  │
                  │ sub edi, eax                           │                                  │
                  │ mov dword [var_50h], edi               │                                  │
                  │ ; [0x5d63a4:4]=0                       │                                  │
                  │ mov dword [0x5d63a4], edi              │                                  │
                  │ mov eax, dword [var_30h]               │                                  │
                  │ mov dword [var_58h], eax               │                                  │
                  │ ; 24                                   │                                  │
                  │ mov eax, 0x18                          │                                  │
                  │ ; [0x5d8164:4]=8                       │                                  │
                  │ mov ecx, dword [0x5d8164]              │                                  │
                  │ cdq                                    │                                  │
                  │ idiv ecx                               │                                  │
                  │ mov edi, dword [var_54h]               │                                  │
                  │ movzx edi, word [edi + eax*2]          │                                  │
                  │ mov esi, dword [var_2ch]               │                                  │
                  │ sub esi, 0xa                           │                                  │
                  │ sub edi, esi                           │                                  │
                  │ mov dword [var_5ch], edi               │                                  │
                  │ ; [0x5d80cc:4]=0                       │                                  │
                  │ mov eax, dword [0x5d80cc]              │                                  │
                  │ ; 248                                  │                                  │
                  │ add eax, 0xf8                          │                                  │
                  │ mov dword [var_3c0h], eax              │                                  │
                  │ mov ecx, dword [var_24h]               │                                  │
                  │ ; 29                                   │                                  │
                  │ add ecx, 0x1d                          │                                  │
                  │ mov eax, ecx                           │                                  │
                  │ add eax, dword [var_28h]               │                                  │
                  │ mul dword [var_5ch]                    │                                  │
                  │ mov dword [var_3c4h], eax              │                                  │
                  │ mov eax, dword [var_3c0h]              │                                  │
                  │ mov edx, dword [var_3c4h]              │                                  │
                  │ add eax, edx                           │                                  │
                  │ add eax, dword [var_58h]               │                                  │
                  │ mov dword [var_44h], eax               │                                  │
                  │ ; [0x5d8098:4]=0                       │                                  │
                  │ mov edi, dword [0x5d8098]              │                                  │
                  │ ; 11                                   │                                  │
                  │ add edi, 0xb                           │                                  │
                  │ ; [0x5d80bc:4]=2                       │                                  │
                  │ add edi, dword [0x5d80bc]              │                                  │
                  │ mov esi, dword [var_30h]               │                                  │
                  │ mov edi, dword [esi + edi*4]           │                                  │
                  │ mov dword [var_3ch], edi               │                                  │
                  │ mov edi, dword [var_20h]               │                                  │
                  │ dec edi                                │                                  │
                  │ mov esi, eax                           │                                  │
                  │ mov edi, dword [esi + edi*4]           │                                  │
                  │ add edi, dword [var_3ch]               │                                  │
                  │ ; [0x5d7d44:4]=0                       │                                  │
                  │ mov dword [0x5d7d44], edi              │                                  │
                  │ push edi                               │                                  │
                  │ push eax                               │                                  │
                  │ ; 602                                  │                                  │
                  │ mov eax, 0x25a                         │                                  │
                  │ mov ecx, dword [var_1ch]               │                                  │
                  │ cdq                                    │                                  │
                  │ idiv ecx                               │                                  │
                  │ push eax                               │                                  │
                  │ ; [0x5d809c:4]=0                       │                                  │
                  │ mov edi, dword [0x5d809c]              │                                  │
                  │ ; 138                                  │                                  │
                  │ add edi, 0x8a                          │                                  │
                  │ push edi                               │                                  │
                  │ call 0x5d150c;[oc]                     │                                  │
                  │ ; [0x5d772c:4]=0                       │                                  │
                  │ mov dword [0x5d772c], eax              │                                  │
                  │ lea eax, [var_60h]                     │                                  │
                  │ push eax                               │                                  │
                  │ ; [0x5d8174:4]=2                       │                                  │
                  │ mov eax, dword [0x5d8174]              │                                  │
                  │ ; 118                                  │                                  │
                  │ add eax, 0x76                          │                                  │
                  │ ; [0x5d817c:4]=7                       │                                  │
                  │ add eax, dword [0x5d817c]              │                                  │
                  │ push eax                               │                                  │
                  │ mov eax, dword [var_38h]               │                                  │
                  │ add eax, dword [var_1ch]               │                                  │
                  │ ; 12                                   │                                  │
                  │ sub eax, 0xc                           │                                  │
                  │ push eax                               │                                  │
                  │ call 0x5be846;[od]                     │                                  │
                  │ mov dword [var_48h], eax               │                                  │
                  │ ; [0x5d80c8:4]=4                       │                                  │
                  │ mov eax, dword [0x5d80c8]              │                                  │
                  │ add eax, 3                             │                                  │
                  │ ; [0x5d8180:4]=8                       │                                  │
                  │ add eax, dword [0x5d8180]              │                                  │
                  │ push eax                               │                                  │
                  │ ; 720                                  │                                  │
                  │ mov eax, 0x2d0                         │                                  │
                  │ mov ecx, dword [var_24h]               │                                  │
                  │ cdq                                    │                                  │
                  │ idiv ecx                               │                                  │
                  │ push eax                               │                                  │
                  │ call 0x5bd436;[oe]                     │                                  │
                  │ mov eax, dword [var_48h]               │                                  │
                  │ add eax, dword [var_3ch]               │                                  │
                  │ mov dword [var_34h], eax               │                                  │
                  │ lea eax, [var_74h]                     │                                  │
                  │ push eax                               │                                  │
                  │ ; [0x5d8130:4]=1                       │                                  │
                  │ mov eax, dword [0x5d8130]              │                                  │
                  │ ; 63                                   │                                  │
                  │ add eax, 0x3f                          │                                  │
                  │ ; [0x5d80d0:4]=0                       │                                  │
                  │ add eax, dword [0x5d80d0]              │                                  │
                  │ push eax                               │                                  │
                  │ mov eax, dword [var_50h]               │                                  │
                  │ mov dword [var_3c8h], eax              │                                  │
                  │ ; 700                                  │                                  │
                  │ mov eax, 0x2bc                         │                                  │
                  │ ; [0x5d80f4:4]=7                       │                                  │
                  │ mov ecx, dword [0x5d80f4]              │                                  │
                  │ cdq                                    │                                  │
                  │ idiv ecx                               │                                  │
                  │ mov dword [var_3cch], eax              │                                  │
                  │ mov eax, dword [var_3c8h]              │                                  │
                  │ mov edi, dword [var_3cch]              │                                  │
                  │ mul dword [var_3cch]                   │                                  │
                  │ mov dword [var_3d0h], eax              │                                  │
                  │ mov edi, eax                           │                                  │
                  │ push eax                               │                                  │
                  │ push dword [var_34h]                   │                                  │
                  │ call dword [0x5d7068];[of]             │                                  │
                  │ mov dword [var_78h], eax               │                                  │
                  │ ; [0x5d8164:4]=8                       │                                  │
                  │ mov eax, dword [0x5d8164]              │                                  │
                  │ sub eax, 6                             │                                  │
                  │ push eax                               │                                  │
                  │ mov eax, dword [var_28h]               │                                  │
                  │ sub eax, 6                             │                                  │
                  │ push eax                               │                                  │
                  │ push dword [var_34h]                   │                                  │
                  │ ; [0x5d772c:4]=0                       │                                  │
                  │ mov eax, dword [0x5d772c]              │                                  │
                  │ ; [0x5d7d44:4]=0                       │                                  │
                  │ add eax, dword [0x5d7d44]              │                                  │
                  │ push eax                               │                                  │
                  │ call 0x5ca6b4;[og]                     │                                  │
                  │ mov eax, dword [var_28h]               │                                  │
                  │ sub eax, 4                             │                                  │
                  │ push eax                               │                                  │
                  │ mov eax, dword [var_38h]               │                                  │
                  │ add eax, dword [var_1ch]               │                                  │
                  │ ; 15                                   │                                  │
                  │ sub eax, 0xf                           │                                  │
                  │ push eax                               │                                  │
                  │ push dword [var_34h]                   │                                  │
                  │ ; [0x5d772c:4]=0                       │                                  │
                  │ mov eax, dword [0x5d772c]              │                                  │
                  │ ; [0x5d7d44:4]=0                       │                                  │
                  │ add eax, dword [0x5d7d44]              │                                  │
                  │ push eax                               │                                  │
                  │ call 0x5ca6b4;[og]                     │                                  │
                  │ push dword [var_48h]                   │                                  │
                  │ push dword [var_4ch]                   │                                  │
                  │ push dword [var_60h]                   │                                  │
                  │ push dword [var_3ch]                   │                                  │
                  │ call 0x5d40fb;[oh]                     │                                  │
                  │ add esp, 0x54                          │                                  │
                  │ ; [0x5d8160:4]=3                       │                                  │
                  │ mov eax, dword [0x5d8160]              │                                  │
                  │ ; [0x5d80c8:4]=4                       │                                  │
                  │ add eax, dword [0x5d80c8]              │                                  │
                  │ mov dword [var_10h], eax               │                                  │
                  │ lea eax, [entry0]                      │                                  │
                  │ mov dword [var_8h], eax                │                                  │
                  │ lea edi, [var_17h]                     │                                  │
                  │ lea esi, [0x5d88b8]                    │                                  │
                  │ mov ecx, 7                             │                                  │
                  │ rep movsb byte es:[edi], byte [esi]    │                                  │
                  │ mov eax, dword [var_10h]               │                                  │
                  │ mov edx, dword [var_1ch]               │                                  │
                  │ ; 13                                   │                                  │
                  │ add edx, 0xd                           │                                  │
                  │ add eax, edx                           │                                  │
                  │ mov dword [var_40h], eax               │                                  │
                  │ ; [0x5d81a4:4]=8                       │                                  │
                  │ mov eax, dword [0x5d81a4]              │                                  │
                  │ sub eax, 8                             │                                  │
                  │ mov dword [var_ch], eax                │                                  │
                  └────────────────────────────────────────┘                                  │
                      v                                                                       │
                      │                                                                       │
                      └──┐                                                                    │
                         │                                                                    └──────┐
  ┌────────────────────────┐                                                                         │
  │                      │ │                                                                         │
  │                ┌───────────────────────────────────────┐                                         │
  │                │  0x5c6c14                             │                                         │
  │                │ ; CODE XREF from entry0 @ 0x5c6c33(x) │                                         │
  │                │ ; [0x5d8158:4]=5                      │                                         │
  │                │ mov ebx, dword [0x5d8158]             │                                         │
  │                │ sub ebx, 5                            │                                         │
  │                │ jmp 0x5c6c36                          │                                         │
  │                └───────────────────────────────────────┘                                         │
  │                    v                                                                             │
  │                    │                                                                             │
 ┌─────────────────────────┐                                                                         │
 ││                      │ │                                                                         │
 ││                ┌───────────────────────────────────────┐                                         │
 ││                │  0x5c6c36                             │                                         │
 ││                │ ; CODE XREF from entry0 @ 0x5c6c1d(x) │                                         │
 ││                │ cmp ebx, dword [var_10h]              │                                         │
 ││                │ jb 0x5c6c1f                           │                                         │
 ││                └───────────────────────────────────────┘                                         │
 ││                      t f                                                                         │
 ││                      │ │                                                                         │
 ││                      │ │                                                                         │
 ││                      │ └───────────────────────────────────────────┐                             │
 ││                      │                                             │                             │
 ││                  ┌────────────────────────────────────┐        ┌─────────────────────────────┐   │
 ││                  │  0x5c6c1f                          │        │  0x5c6c3b                   │   │
 ││                  │ mov eax, dword [var_ch]            │        │ mov eax, dword [var_ch]     │   │
 ││                  │ add eax, ebx                       │        │ mov ebx, eax                │   │
 ││                  │ mov edx, dword [var_8h]            │        │ add ebx, dword [var_40h]    │   │
 ││                  │ mov al, byte [edx + eax]           │        └─────────────────────────────┘   │
 ││                  │ cmp al, byte [ebp + ebx - 0x17]    │            v                             │
 ││                  │ je 0x5c6c35                        │            │                             │
 ││                  └────────────────────────────────────┘            │                             │
 ││                        t f                                         │                             │
 ││                        │ │                                         │                             │
 ││    ┌───────────────────┘ │                                         │                             │
 ││    │                     └───┐                                     │                             │
 ││    │                         │                             ┌───────┘                             │
┌────────────────────────────────────────────────────────────────┐                                   │
│││    │                         │                             │ │                                   │
│││┌────────────────────┐    ┌───────────────────────┐   ┌───────────────────────────────────────┐   │
││││  0x5c6c35          │    │  0x5c6c30             │   │  0x5c6c43                             │   │
││││ inc ebx            │    │ inc dword [var_ch]    │   │ ; CODE XREF from entry0 @ 0x5c6cee(x) │   │
│││└────────────────────┘    │ jmp 0x5c6c14          │   │ mov eax, dword [var_8h]               │   │
│││    v                     └───────────────────────┘   │ mov edx, ebx                          │   │
│││    │                         v                       │ sub edx, dword [var_40h]              │   │
│││    │                         │                       │ mov cl, byte [eax + ebx]              │   │
│││    │                         │                       │ mov byte [eax + edx], cl              │   │
│││    │                         │                       │ mov edi, eax                          │   │
│││    │                         │                       │ mov esi, dword [var_38h]              │   │
│││    │                         │                       │ ; 174                                 │   │
│││    │                         │                       │ add esi, 0xae                         │   │
│││    │                         │                       │ add esi, dword [var_2ch]              │   │
│││    │                         │                       │ mov eax, 5                            │   │
│││    │                         │                       │ mov ecx, dword [var_24h]              │   │
│││    │                         │                       │ cdq                                   │   │
│││    │                         │                       │ idiv ecx                              │   │
│││    │                         │                       │ mov ecx, ebx                          │   │
│││    │                         │                       │ add ecx, eax                          │   │
│││    │                         │                       │ movzx edx, byte [edi + ecx]           │   │
│││    │                         │                       │ cmp esi, edx                          │   │
│││    │                         │                       │ je 0x5c6cb9                           │   │
│││    │                         │                       └───────────────────────────────────────┘   │
│││    │                         │                               f t                                 │
│││    │                         │                               │ │                                 │
││└────│─────────────────────────┘                               │ │                                 │
│└─────┘                                                         │ │                                 │
│                                                                │ └────────────┐                    │
│                        ┌───────────────────────────────────────┘              │                    │
│                        │                                                      │                    │
│                    ┌────────────────────────────────┐                         │                    │
│                    │  0x5c6c76                      │                         │                    │
│                    │ ; [0x5d8150:4]=8               │                         │                    │
│                    │ mov esi, dword [0x5d8150]      │                         │                    │
│                    │ ; [0x5d809c:4]=0               │                         │                    │
│                    │ add esi, dword [0x5d809c]      │                         │                    │
│                    │ sub esi, 7                     │                         │                    │
│                    │ mov edx, ebx                   │                         │                    │
│                    │ add edx, esi                   │                         │                    │
│                    │ movzx edx, byte [edi + edx]    │                         │                    │
│                    │ mov dword [var_3d8h], edx      │                         │                    │
│                    │ ; 585                          │                         │                    │
│                    │ mov eax, 0x249                 │                         │                    │
│                    │ mov dword [var_3d4h], eax      │                         │                    │
│                    │ ; [0x5d8160:4]=3               │                         │                    │
│                    │ mov ecx, dword [0x5d8160]      │                         │                    │
│                    │ cdq                            │                         │                    │
│                    │ idiv ecx                       │                         │                    │
│                    │ mov dword [var_3dch], eax      │                         │                    │
│                    │ mov edi, dword [var_3d8h]      │                         │                    │
│                    │ mov esi, eax                   │                         │                    │
│                    │ cmp edi, eax                   │                         │                    │
│                    │ jne 0x5c6cd0                   │                         │                    │
│                    └────────────────────────────────┘                         │                    │
│                            f t                                                │                    │
│                            │ │                                                │                    │
│                            │ └───────────────────────┐                        │                    │
│                            └───────────────────────────────────────┐          │                    │
│                                                      │             │ ┌────────┘                    │
│                                                      │             │ │                             │
│                                                      │       ┌────────────────────────────────┐    │
│                                                      │       │  0x5c6cb9                      │    │
│                                                      │       │ mov edi, dword [var_8h]        │    │
│                                                      │       │ movzx edx, byte [edi + ebx]    │    │
│                                                      │       │ mov edi, dword [var_20h]       │    │
│                                                      │       │ ; 192                          │    │
│                                                      │       │ add edi, 0xc0                  │    │
│                                                      │       │ add edi, dword [var_24h]       │    │
│                                                      │       │ cmp edx, edi                   │    │
│                                                      │       │ je 0x5c6cf3                    │    │
│                                                      │       └────────────────────────────────┘    │
│                                                      │             t f                             │
│                                                      │             │ │                             │
│                                                      │             │ │                             │
│                                  ┌───────────────────│───────────────┘                             │
│                                  │ ┌─────────────────┘             │                               │
│                                  │ │                               │                               │
│                            ┌──────────────────────────────┐    ┌──────────────────────────────┐    │
│                            │  0x5c6cd0                    │    │  0x5c6cf3                    │    │
│                            │ mov eax, dword [var_8h]      │    │ inc ebx                      │    │
│                            │ mov dword [var_3e0h], eax    │    │ sub ebx, dword [var_40h]     │    │
│                            │ mov eax, dword [var_ch]      │    │ ; [0x5d865c:4]=457           │    │
│                            │ mul ebx                      │    │ mov eax, dword [0x5d865c]    │    │
│                            │ mov dword [var_3e4h], eax    │    │ mov dword [var_4h], eax      │    │
│                            │ mov edx, dword [var_3e0h]    │    │ jmp 0x5c6d15                 │    │
│                            │ mov byte [edx + ebx], al     │    └──────────────────────────────┘    │
│                            │ inc ebx                      │        v                               │
│                            │ jmp 0x5c6c43                 │        │                               │
│                            └──────────────────────────────┘        │                               │
│                                v                                   │                               │
│                                │                                   │                               │
└────────────────────────────────┘                                   │                               │
                             ┌───────────────────────────────────────┘                               │
        ┌──────────────────────┐                                                                     │
        │                    │ │                                                                     │
        │              ┌───────────────────────────────────────┐                                     │
        │              │  0x5c6d15                             │                                     │
        │              │ ; CODE XREF from entry0 @ 0x5c6cff(x) │                                     │
        │              │ ; 467                                 │                                     │
        │              │ mov eax, 0x1d3                        │                                     │
        │              │ ; [0x5d80a4:4]=6                      │                                     │
        │              │ mov edx, dword [0x5d80a4]             │                                     │
        │              │ ; [0x5d80b8:4]=0                      │                                     │
        │              │ add edx, dword [0x5d80b8]             │                                     │
        │              │ sub edx, 5                            │                                     │
        │              │ sub eax, edx                          │                                     │
        │              │ cmp dword [var_4h], eax               │                                     │
        │              │ jb 0x5c6d01                           │                                     │
        │              └───────────────────────────────────────┘                                     │
        │                    t f                                                                     │
        │                    │ │                                                                     │
        │    ┌───────────────┘ │                                                                     │
        │    │                 └─────────────────────┐                                               │
        │    │                                       │                                               │
        │┌──────────────────────────────────┐    ┌──────────────────────────────────────────────┐    │
        ││  0x5c6d01                        │    │  0x5c6d30                                    │    │
        ││ mov eax, dword [var_8h]          │    │ mov eax, dword [var_34h]                     │    │
        ││ mov edx, dword [var_4h]          │    │ mov dword [var_64h], eax                     │    │
        ││ mov dl, byte [edx + 0x5d8488]    │    │ mov eax, ebx                                 │    │
        ││ mov byte [eax + ebx], dl         │    │ add eax, dword [var_8h]                      │    │
        ││ inc ebx                          │    │ mov dword [var_68h], eax                     │    │
        ││ inc dword [var_4h]               │    │ mov edi, dword [var_8h]                      │    │
        │└──────────────────────────────────┘    │ ; 233                                        │    │
        │    v                                   │ mov eax, 0xe9                                │    │
        │    │                                   │ ; [0x5d81a8:4]=1                             │    │
        │    │                                   │ mov ecx, dword [0x5d81a8]                    │    │
        │    │                                   │ cdq                                          │    │
        │    │                                   │ idiv ecx                                     │    │
        │    │                                   │ mov edx, eax                                 │    │
        │    │                                   │ mov byte [edi + ebx], dl                     │    │
        │    │                                   │ mov eax, dword [var_64h]                     │    │
        │    │                                   │ mov edx, dword [var_24h]                     │    │
        │    │                                   │ add edx, 0xfffffff9                          │    │
        │    │                                   │ sub edx, dword [var_68h]                     │    │
        │    │                                   │ add eax, edx                                 │    │
        │    │                                   │ mov edx, dword [var_1ch]                     │    │
        │    │                                   │ sub edx, 4                                   │    │
        │    │                                   │ sub eax, edx                                 │    │
        │    │                                   │ mov dword [var_6ch], eax                     │    │
        │    │                                   │ mov edi, dword [var_1ch]                     │    │
        │    │                                   │ mov esi, edi                                 │    │
        │    │                                   │ sub esi, 7                                   │    │
        │    │                                   │ mov edx, dword [var_20h]                     │    │
        │    │                                   │ add edx, edi                                 │    │
        │    │                                   │ mov edi, edx                                 │    │
        │    │                                   │ sub edi, 0xa                                 │    │
        │    │                                   │ mov edx, ebx                                 │    │
        │    │                                   │ add edx, edi                                 │    │
        │    │                                   │ mov edi, edx                                 │    │
        │    │                                   │ add edi, dword [var_8h]                      │    │
        │    │                                   │ mov edx, eax                                 │    │
        │    │                                   │ mov dword [edi + esi*4], edx                 │    │
        │    │                                   │ add esp, edi                                 │    │
        │    │                                   │ push ecx                                     │    │
        │    │                                   │ xor dword [esp + eax*2 - 0x10e7f2c7], ecx    │    │
        │    │                                   │ pop es                                       │    │
        │    │                                   │ mov ebx, 0x29d68c5f                          │    │
        │    │                                   │ pop esi                                      │    │
        │    │                                   │ in eax, 4                                    │    │
        │    │                                   │ adc dword [ecx + 8], 0xbeb3302b              │    │
        │    │                                   │ sub byte [edi + 0x5e], bl                    │    │
        │    │                                   └──────────────────────────────────────────────┘    │
        │    │                                       v                                               │
        │    │                                       │                                               │
        └────┘                                       │                                               │
                                                     └────────────────────────────┐                  │
                                                                                  │ ┌────────────────┘
                                                                                  │ │
                                                                            ┌────────────────────┐
                                                                            │  0x5c6daa          │
                                                                            │ pop ebx            │
                                                                            │ leave              │
                                                                            │ ret 4              │
                                                                            └────────────────────┘
[0x005c694e]>
```

There are lot of instructions we need to reduce time to analyze, we can't analyze all instructions, we can't analyze dynamically because of crash with anti debug features.

Open IDA Free, search *LoadLibraryW* in *Imports* and click on it to go to *position in import table memory*

```

```

```
┌──(kali㉿kali)-[~/Downloads]
└─$ python -i run_malware_winapi32.py out.bin
[WARNING ]: Create dummy entry for 'kernel32.dll'
[WARNING ]: Create dummy entry for 'user32.dll'
[WARNING ]: Create dummy entry for 'gdi32.dll'
004A5EFC PUSH       0x12010
EAX 00000000 EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FFEC EBP 00000000 EIP 004A5F01 zf 0 nf 0 of 0 cf 0
004A5F01 PUSH       0x405CE8
EAX 00000000 EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FFE8 EBP 00000000 EIP 004A5F06 zf 0 nf 0 of 0 cf 0
004A5F06 PUSH       0x546E78
EAX 00000000 EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FFE4 EBP 00000000 EIP 004A5F0B zf 0 nf 0 of 0 cf 0
004A5F0B CALL       loc_4ad750
EAX 00000000 EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FFE0 EBP 00000000 EIP 004AD750 zf 0 nf 0 of 0 cf 0
004AD750 MOV        EDI, EDI
EAX 00000000 EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FFE0 EBP 00000000 EIP 004AD752 zf 0 nf 0 of 0 cf 0
004AD752 PUSH       EBP
EAX 00000000 EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FFDC EBP 00000000 EIP 004AD753 zf 0 nf 0 of 0 cf 0
004AD753 MOV        EBP, ESP
EAX 00000000 EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FFDC EBP 0013FFDC EIP 004AD755 zf 0 nf 0 of 0 cf 0
004AD755 SUB        ESP, 0x40
EAX 00000000 EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD758 zf 0 nf 0 of 0 cf 0
004AD758 MOV        EAX, DWORD PTR [0x4C9510]
EAX BB40E64E EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD75D zf 0 nf 0 of 0 cf 0
004AD75D XOR        EAX, EBP
EAX BB531992 EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD75F zf 0 nf 1 of 0 cf 0
004AD75F MOV        DWORD PTR [EBP + 0xFFFFFFF8], EAX
EAX BB531992 EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD762 zf 0 nf 1 of 0 cf 0
004AD762 MOV        DWORD PTR [EBP + 0xFFFFFFE0], 0x0
EAX BB531992 EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD769 zf 0 nf 1 of 0 cf 0
004AD769 CALL       loc_4a0630
EAX BB531992 EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF98 EBP 0013FFDC EIP 004A0630 zf 0 nf 1 of 0 cf 0
004A0630 MOV        EDI, EDI
EAX BB531992 EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF98 EBP 0013FFDC EIP 004A0632 zf 0 nf 1 of 0 cf 0
004A0632 PUSH       EBP
EAX BB531992 EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF94 EBP 0013FFDC EIP 004A0633 zf 0 nf 1 of 0 cf 0
004A0633 MOV        EBP, ESP
EAX BB531992 EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF94 EBP 0013FF94 EIP 004A0635 zf 0 nf 1 of 0 cf 0
004A0635 PUSH       0x0
EAX BB531992 EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF90 EBP 0013FF94 EIP 004A0637 zf 0 nf 1 of 0 cf 0
004A0637 CALL       DWORD PTR [0x401254]
EAX BB531992 EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF8C EBP 0013FF94 EIP 71111934 zf 0 nf 1 of 0 cf 0
[INFO    ]: kernel32_EncodePointer(0x0) ret addr: 0x4a063d
004A063D POP        EBP
EAX ABABABAB EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF98 EBP 0013FFDC EIP 004A063E zf 0 nf 1 of 0 cf 0
004A063E RET        
EAX ABABABAB EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD76E zf 0 nf 1 of 0 cf 0
004AD76E MOV        DWORD PTR [EBP + 0xFFFFFFFC], EAX
EAX ABABABAB EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD771 zf 0 nf 1 of 0 cf 0
004AD771 MOV        DWORD PTR [EBP + 0xFFFFFFE4], 0x0
EAX ABABABAB EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD778 zf 0 nf 1 of 0 cf 0
004AD778 MOV        DWORD PTR [EBP + 0xFFFFFFD8], 0x0
EAX ABABABAB EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD77F zf 0 nf 1 of 0 cf 0
004AD77F MOV        DWORD PTR [EBP + 0xFFFFFFE8], 0x0
EAX ABABABAB EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD786 zf 0 nf 1 of 0 cf 0
004AD786 CMP        DWORD PTR [0x547650], 0x0
EAX ABABABAB EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD78D zf 1 nf 0 of 0 cf 0
004AD78D JNZ        loc_4ad857
EAX ABABABAB EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD793 zf 1 nf 0 of 0 cf 0
004AD793 PUSH       0x407FB4
EAX ABABABAB EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF98 EBP 0013FFDC EIP 004AD798 zf 1 nf 0 of 0 cf 0
004AD798 CALL       DWORD PTR [0x401110]
EAX ABABABAB EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF94 EBP 0013FFDC EIP 71111424 zf 1 nf 0 of 0 cf 0
[INFO    ]: kernel32_LoadLibrary(dllname=0x407fb4) ret addr: 0x4ad79e
004AD79E MOV        DWORD PTR [EBP + 0xFFFFFFD4], EAX
EAX 71112000 EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD7A1 zf 1 nf 0 of 0 cf 0
004AD7A1 CMP        DWORD PTR [EBP + 0xFFFFFFD4], 0x0
EAX 71112000 EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD7A5 zf 0 nf 0 of 0 cf 0
004AD7A5 JNZ        loc_4ad7ae
EAX 71112000 EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD7AE zf 0 nf 0 of 0 cf 0
004AD7AE PUSH       0x407FA8
EAX 71112000 EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF98 EBP 0013FFDC EIP 004AD7B3 zf 0 nf 0 of 0 cf 0
004AD7B3 MOV        EAX, DWORD PTR [EBP + 0xFFFFFFD4]
EAX 71112000 EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF98 EBP 0013FFDC EIP 004AD7B6 zf 0 nf 0 of 0 cf 0
004AD7B6 PUSH       EAX
EAX 71112000 EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF94 EBP 0013FFDC EIP 004AD7B7 zf 0 nf 0 of 0 cf 0
004AD7B7 CALL       DWORD PTR [0x401068]
EAX 71112000 EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF90 EBP 0013FFDC EIP 71111184 zf 0 nf 0 of 0 cf 0
[INFO    ]: kernel32_GetProcAddress(libbase=0x71112000, fname=0x407fa8) ret addr: 0x4ad7bd
004AD7BD MOV        DWORD PTR [EBP + 0xFFFFFFE0], EAX
EAX 71112024 EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD7C0 zf 0 nf 0 of 0 cf 0
004AD7C0 CMP        DWORD PTR [EBP + 0xFFFFFFE0], 0x0
EAX 71112024 EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD7C4 zf 0 nf 0 of 0 cf 0
004AD7C4 JNZ        loc_4ad7cd
EAX 71112024 EBX 00000000 ECX 00000000 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD7CD zf 0 nf 0 of 0 cf 0
004AD7CD MOV        ECX, DWORD PTR [EBP + 0xFFFFFFE0]
EAX 71112024 EBX 00000000 ECX 71112024 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD7D0 zf 0 nf 0 of 0 cf 0
004AD7D0 PUSH       ECX
EAX 71112024 EBX 00000000 ECX 71112024 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF98 EBP 0013FFDC EIP 004AD7D1 zf 0 nf 0 of 0 cf 0
004AD7D1 CALL       DWORD PTR [0x401254]
EAX 71112024 EBX 00000000 ECX 71112024 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF94 EBP 0013FFDC EIP 71111934 zf 0 nf 0 of 0 cf 0
[INFO    ]: kernel32_EncodePointer(0x71112024) ret addr: 0x4ad7d7
004AD7D7 MOV        DWORD PTR [0x547650], EAX
EAX DABA8B8F EBX 00000000 ECX 71112024 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD7DC zf 0 nf 0 of 0 cf 0
004AD7DC PUSH       0x407F98
EAX DABA8B8F EBX 00000000 ECX 71112024 EDX 00000000 ESI 00000000 EDI 00000000 ESP 0013FF98 EBP 0013FFDC EIP 004AD7E1 zf 0 nf 0 of 0 cf 0
004AD7E1 MOV        EDX, DWORD PTR [EBP + 0xFFFFFFD4]
EAX DABA8B8F EBX 00000000 ECX 71112024 EDX 71112000 ESI 00000000 EDI 00000000 ESP 0013FF98 EBP 0013FFDC EIP 004AD7E4 zf 0 nf 0 of 0 cf 0
004AD7E4 PUSH       EDX
EAX DABA8B8F EBX 00000000 ECX 71112024 EDX 71112000 ESI 00000000 EDI 00000000 ESP 0013FF94 EBP 0013FFDC EIP 004AD7E5 zf 0 nf 0 of 0 cf 0
004AD7E5 CALL       DWORD PTR [0x401068]
EAX DABA8B8F EBX 00000000 ECX 71112024 EDX 71112000 ESI 00000000 EDI 00000000 ESP 0013FF90 EBP 0013FFDC EIP 71111184 zf 0 nf 0 of 0 cf 0
[INFO    ]: kernel32_GetProcAddress(libbase=0x71112000, fname=0x407f98) ret addr: 0x4ad7eb
004AD7EB PUSH       EAX
EAX 71112034 EBX 00000000 ECX 71112024 EDX 71112000 ESI 00000000 EDI 00000000 ESP 0013FF98 EBP 0013FFDC EIP 004AD7EC zf 0 nf 0 of 0 cf 0
004AD7EC CALL       DWORD PTR [0x401254]
EAX 71112034 EBX 00000000 ECX 71112024 EDX 71112000 ESI 00000000 EDI 00000000 ESP 0013FF94 EBP 0013FFDC EIP 71111934 zf 0 nf 0 of 0 cf 0
[INFO    ]: kernel32_EncodePointer(0x71112034) ret addr: 0x4ad7f2
004AD7F2 MOV        DWORD PTR [0x547654], EAX
EAX DABA8B9F EBX 00000000 ECX 71112024 EDX 71112000 ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD7F7 zf 0 nf 0 of 0 cf 0
004AD7F7 PUSH       0x407F84
EAX DABA8B9F EBX 00000000 ECX 71112024 EDX 71112000 ESI 00000000 EDI 00000000 ESP 0013FF98 EBP 0013FFDC EIP 004AD7FC zf 0 nf 0 of 0 cf 0
004AD7FC MOV        EAX, DWORD PTR [EBP + 0xFFFFFFD4]
EAX 71112000 EBX 00000000 ECX 71112024 EDX 71112000 ESI 00000000 EDI 00000000 ESP 0013FF98 EBP 0013FFDC EIP 004AD7FF zf 0 nf 0 of 0 cf 0
004AD7FF PUSH       EAX
EAX 71112000 EBX 00000000 ECX 71112024 EDX 71112000 ESI 00000000 EDI 00000000 ESP 0013FF94 EBP 0013FFDC EIP 004AD800 zf 0 nf 0 of 0 cf 0
004AD800 CALL       DWORD PTR [0x401068]
EAX 71112000 EBX 00000000 ECX 71112024 EDX 71112000 ESI 00000000 EDI 00000000 ESP 0013FF90 EBP 0013FFDC EIP 71111184 zf 0 nf 0 of 0 cf 0
[INFO    ]: kernel32_GetProcAddress(libbase=0x71112000, fname=0x407f84) ret addr: 0x4ad806
004AD806 PUSH       EAX
EAX 71112044 EBX 00000000 ECX 71112024 EDX 71112000 ESI 00000000 EDI 00000000 ESP 0013FF98 EBP 0013FFDC EIP 004AD807 zf 0 nf 0 of 0 cf 0
004AD807 CALL       DWORD PTR [0x401254]
EAX 71112044 EBX 00000000 ECX 71112024 EDX 71112000 ESI 00000000 EDI 00000000 ESP 0013FF94 EBP 0013FFDC EIP 71111934 zf 0 nf 0 of 0 cf 0
[INFO    ]: kernel32_EncodePointer(0x71112044) ret addr: 0x4ad80d
004AD80D MOV        DWORD PTR [0x547658], EAX
EAX DABA8BEF EBX 00000000 ECX 71112024 EDX 71112000 ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD812 zf 0 nf 0 of 0 cf 0
004AD812 PUSH       0x407F68
EAX DABA8BEF EBX 00000000 ECX 71112024 EDX 71112000 ESI 00000000 EDI 00000000 ESP 0013FF98 EBP 0013FFDC EIP 004AD817 zf 0 nf 0 of 0 cf 0
004AD817 MOV        ECX, DWORD PTR [EBP + 0xFFFFFFD4]
EAX DABA8BEF EBX 00000000 ECX 71112000 EDX 71112000 ESI 00000000 EDI 00000000 ESP 0013FF98 EBP 0013FFDC EIP 004AD81A zf 0 nf 0 of 0 cf 0
004AD81A PUSH       ECX
EAX DABA8BEF EBX 00000000 ECX 71112000 EDX 71112000 ESI 00000000 EDI 00000000 ESP 0013FF94 EBP 0013FFDC EIP 004AD81B zf 0 nf 0 of 0 cf 0
004AD81B CALL       DWORD PTR [0x401068]
EAX DABA8BEF EBX 00000000 ECX 71112000 EDX 71112000 ESI 00000000 EDI 00000000 ESP 0013FF90 EBP 0013FFDC EIP 71111184 zf 0 nf 0 of 0 cf 0
[INFO    ]: kernel32_GetProcAddress(libbase=0x71112000, fname=0x407f68) ret addr: 0x4ad821
004AD821 MOV        DWORD PTR [EBP + 0xFFFFFFE0], EAX
EAX 71112054 EBX 00000000 ECX 71112000 EDX 71112000 ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD824 zf 0 nf 0 of 0 cf 0
004AD824 MOV        EDX, DWORD PTR [EBP + 0xFFFFFFE0]
EAX 71112054 EBX 00000000 ECX 71112000 EDX 71112054 ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD827 zf 0 nf 0 of 0 cf 0
004AD827 PUSH       EDX
EAX 71112054 EBX 00000000 ECX 71112000 EDX 71112054 ESI 00000000 EDI 00000000 ESP 0013FF98 EBP 0013FFDC EIP 004AD828 zf 0 nf 0 of 0 cf 0
004AD828 CALL       DWORD PTR [0x401254]
EAX 71112054 EBX 00000000 ECX 71112000 EDX 71112054 ESI 00000000 EDI 00000000 ESP 0013FF94 EBP 0013FFDC EIP 71111934 zf 0 nf 0 of 0 cf 0
[INFO    ]: kernel32_EncodePointer(0x71112054) ret addr: 0x4ad82e
004AD82E MOV        DWORD PTR [0x547660], EAX
EAX DABA8BFF EBX 00000000 ECX 71112000 EDX 71112054 ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD833 zf 0 nf 0 of 0 cf 0
004AD833 CMP        DWORD PTR [0x547660], 0x0
EAX DABA8BFF EBX 00000000 ECX 71112000 EDX 71112054 ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD83A zf 0 nf 1 of 0 cf 0
004AD83A JZ         loc_4ad857
EAX DABA8BFF EBX 00000000 ECX 71112000 EDX 71112054 ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD83C zf 0 nf 1 of 0 cf 0
004AD83C PUSH       0x407F50
EAX DABA8BFF EBX 00000000 ECX 71112000 EDX 71112054 ESI 00000000 EDI 00000000 ESP 0013FF98 EBP 0013FFDC EIP 004AD841 zf 0 nf 1 of 0 cf 0
004AD841 MOV        EAX, DWORD PTR [EBP + 0xFFFFFFD4]
EAX 71112000 EBX 00000000 ECX 71112000 EDX 71112054 ESI 00000000 EDI 00000000 ESP 0013FF98 EBP 0013FFDC EIP 004AD844 zf 0 nf 1 of 0 cf 0
004AD844 PUSH       EAX
EAX 71112000 EBX 00000000 ECX 71112000 EDX 71112054 ESI 00000000 EDI 00000000 ESP 0013FF94 EBP 0013FFDC EIP 004AD845 zf 0 nf 1 of 0 cf 0
004AD845 CALL       DWORD PTR [0x401068]
EAX 71112000 EBX 00000000 ECX 71112000 EDX 71112054 ESI 00000000 EDI 00000000 ESP 0013FF90 EBP 0013FFDC EIP 71111184 zf 0 nf 1 of 0 cf 0
[INFO    ]: kernel32_GetProcAddress(libbase=0x71112000, fname=0x407f50) ret addr: 0x4ad84b
004AD84B PUSH       EAX
EAX 71112064 EBX 00000000 ECX 71112000 EDX 71112054 ESI 00000000 EDI 00000000 ESP 0013FF98 EBP 0013FFDC EIP 004AD84C zf 0 nf 1 of 0 cf 0
004AD84C CALL       DWORD PTR [0x401254]
EAX 71112064 EBX 00000000 ECX 71112000 EDX 71112054 ESI 00000000 EDI 00000000 ESP 0013FF94 EBP 0013FFDC EIP 71111934 zf 0 nf 1 of 0 cf 0
[INFO    ]: kernel32_EncodePointer(0x71112064) ret addr: 0x4ad852
004AD852 MOV        DWORD PTR [0x54765C], EAX
EAX DABA8BCF EBX 00000000 ECX 71112000 EDX 71112054 ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD857 zf 0 nf 1 of 0 cf 0
004AD857 MOV        ECX, DWORD PTR [0x54765C]
EAX DABA8BCF EBX 00000000 ECX DABA8BCF EDX 71112054 ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD85D zf 0 nf 1 of 0 cf 0
004AD85D CMP        ECX, DWORD PTR [EBP + 0xFFFFFFFC]
EAX DABA8BCF EBX 00000000 ECX DABA8BCF EDX 71112054 ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD860 zf 0 nf 0 of 0 cf 0
004AD860 JZ         loc_4ad8ca
EAX DABA8BCF EBX 00000000 ECX DABA8BCF EDX 71112054 ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD862 zf 0 nf 0 of 0 cf 0
004AD862 MOV        EDX, DWORD PTR [0x547660]
EAX DABA8BCF EBX 00000000 ECX DABA8BCF EDX DABA8BFF ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD868 zf 0 nf 0 of 0 cf 0
004AD868 CMP        EDX, DWORD PTR [EBP + 0xFFFFFFFC]
EAX DABA8BCF EBX 00000000 ECX DABA8BCF EDX DABA8BFF ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD86B zf 0 nf 0 of 0 cf 0
004AD86B JZ         loc_4ad8ca
EAX DABA8BCF EBX 00000000 ECX DABA8BCF EDX DABA8BFF ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD86D zf 0 nf 0 of 0 cf 0
004AD86D MOV        EAX, DWORD PTR [0x54765C]
EAX DABA8BCF EBX 00000000 ECX DABA8BCF EDX DABA8BFF ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD872 zf 0 nf 0 of 0 cf 0
004AD872 PUSH       EAX
EAX DABA8BCF EBX 00000000 ECX DABA8BCF EDX DABA8BFF ESI 00000000 EDI 00000000 ESP 0013FF98 EBP 0013FFDC EIP 004AD873 zf 0 nf 0 of 0 cf 0
004AD873 CALL       DWORD PTR [0x401258]
EAX DABA8BCF EBX 00000000 ECX DABA8BCF EDX DABA8BFF ESI 00000000 EDI 00000000 ESP 0013FF94 EBP 0013FFDC EIP 71111944 zf 0 nf 0 of 0 cf 0
[INFO    ]: kernel32_DecodePointer(0xdaba8bcf) ret addr: 0x4ad879
004AD879 MOV        DWORD PTR [EBP + 0xFFFFFFD0], EAX
EAX 71112064 EBX 00000000 ECX DABA8BCF EDX DABA8BFF ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD87C zf 0 nf 0 of 0 cf 0
004AD87C MOV        ECX, DWORD PTR [0x547660]
EAX 71112064 EBX 00000000 ECX DABA8BFF EDX DABA8BFF ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD882 zf 0 nf 0 of 0 cf 0
004AD882 PUSH       ECX
EAX 71112064 EBX 00000000 ECX DABA8BFF EDX DABA8BFF ESI 00000000 EDI 00000000 ESP 0013FF98 EBP 0013FFDC EIP 004AD883 zf 0 nf 0 of 0 cf 0
004AD883 CALL       DWORD PTR [0x401258]
EAX 71112064 EBX 00000000 ECX DABA8BFF EDX DABA8BFF ESI 00000000 EDI 00000000 ESP 0013FF94 EBP 0013FFDC EIP 71111944 zf 0 nf 0 of 0 cf 0
[INFO    ]: kernel32_DecodePointer(0xdaba8bff) ret addr: 0x4ad889
004AD889 MOV        DWORD PTR [EBP + 0xFFFFFFCC], EAX
EAX 71112054 EBX 00000000 ECX DABA8BFF EDX DABA8BFF ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD88C zf 0 nf 0 of 0 cf 0
004AD88C CMP        DWORD PTR [EBP + 0xFFFFFFD0], 0x0
EAX 71112054 EBX 00000000 ECX DABA8BFF EDX DABA8BFF ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD890 zf 0 nf 0 of 0 cf 0
004AD890 JZ         loc_4ad8ca
EAX 71112054 EBX 00000000 ECX DABA8BFF EDX DABA8BFF ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD892 zf 0 nf 0 of 0 cf 0
004AD892 CMP        DWORD PTR [EBP + 0xFFFFFFCC], 0x0
EAX 71112054 EBX 00000000 ECX DABA8BFF EDX DABA8BFF ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD896 zf 0 nf 0 of 0 cf 0
004AD896 JZ         loc_4ad8ca
EAX 71112054 EBX 00000000 ECX DABA8BFF EDX DABA8BFF ESI 00000000 EDI 00000000 ESP 0013FF9C EBP 0013FFDC EIP 004AD898 zf 0 nf 0 of 0 cf 0
004AD898 CALL       DWORD PTR [EBP + 0xFFFFFFD0]
EAX 71112054 EBX 00000000 ECX DABA8BFF EDX DABA8BFF ESI 00000000 EDI 00000000 ESP 0013FF98 EBP 0013FFDC EIP 71112064 zf 0 nf 0 of 0 cf 0
Traceback (most recent call last):
  File "/home/kali/Downloads/run_malware_winapi32.py", line 11, in <module>
    sb.run(addr=0x004A5EFC)
  File "/usr/local/lib/python3.11/dist-packages/miasm-0.1.5.dev41-py3.11-linux-x86_64.egg/miasm/analysis/sandbox.py", line 529, in run
    super(Sandbox_Win_x86_32, self).run(addr)
  File "/usr/local/lib/python3.11/dist-packages/miasm-0.1.5.dev41-py3.11-linux-x86_64.egg/miasm/analysis/sandbox.py", line 136, in run
    self.jitter.continue_run(trace=True)
  File "/usr/local/lib/python3.11/dist-packages/miasm-0.1.5.dev41-py3.11-linux-x86_64.egg/miasm/jitter/jitload.py", line 430, in continue_run
    return next(self.run_iterator)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.11/dist-packages/miasm-0.1.5.dev41-py3.11-linux-x86_64.egg/miasm/jitter/jitload.py", line 369, in runiter_once
    for res in self.breakpoints_handler.call_callbacks(self.pc, self):
  File "/usr/local/lib/python3.11/dist-packages/miasm-0.1.5.dev41-py3.11-linux-x86_64.egg/miasm/jitter/jitload.py", line 129, in call_callbacks
    res = c(*args)
          ^^^^^^^^
  File "/usr/local/lib/python3.11/dist-packages/miasm-0.1.5.dev41-py3.11-linux-x86_64.egg/miasm/jitter/jitload.py", line 517, in handle_lib
    raise ValueError('unknown api', hex(jitter.pc), repr(fname))
ValueError: ('unknown api', '0x71112064', "'user32_GetProcessWindowStation'")
>>> from miasm.os_dep.common import get_win_str_a, get_win_str_w
>>> get_win_str_w(sb.jitter, 0x407fb4)
'USER32.DLL'
>>> get_win_str_a(sb.jitter, 0x407fa8)
'MessageBoxW'
>>> get_win_str_a(sb.jitter, 0x407f98)
'GetActiveWindow'
>>> get_win_str_a(sb.jitter, 0x407f84)
'GetLastActivePopup'
>>> get_win_str_a(sb.jitter, 0x407f68)
'GetUserObjectInformationW'
>>> get_win_str_a(sb.jitter, 0x407f50)
'GetProcessWindowStation'
>>> 
```

On Windows with *API Logger*, modify *db.txt* config file to comment (with `;`) the `GetTickCount` function API and run `challenge.exe`:

```
API Logger v1.8
(C)2004-2011 black_ninja

Fri Sep 13 1:30:00 2024

QPC Frequency=10000000 tics/sec

Functions ready to hook: 1281
Total function in DB   : 1281
ERROR: Function LocalCompact already hooked. Hooker function: GlobalCompact
ERROR: Function RequestDeviceWakeup already hooked. Hooker function: CancelDeviceWakeupRequest
ERROR: Function RequestWakeupLatency already hooked. Hooker function: CancelDeviceWakeupRequest
ERROR: Function _lread already hooked. Hooker function: _hread
ERROR: Function _lwrite already hooked. Hooker function: _hwrite
ERROR: Can't set hook to DdeSetQualityOfService : Function len less than 5 bytes
ERROR: Function DestroyIcon already hooked. Hooker function: DestroyCursor
ERROR: Function LoadMenuIndirectW already hooked. Hooker function: LoadMenuIndirectA
ERROR: Function RegisterWindowMessageA already hooked. Hooker function: RegisterClipboardFormatA
ERROR: Function RegisterWindowMessageW already hooked. Hooker function: RegisterClipboardFormatW
ERROR: Can't set hook to SetDebugErrorLevel : Function len less than 5 bytes
ERROR: Can't set hook to SetMessageQueue : Function len less than 5 bytes
ERROR: Can't set hook to WINNLSGetIMEHotkey : Function len less than 5 bytes

LOG START

01:30:00:027:950  challen~.exe 0049D4D7 0FAC VirtualProtect(005BB000, 00030000, 00000040, 007EFF54) ret: 00000001 [19] [191]
01:30:00:367:592  challen~.exe 005BD4CD 0FAC CreateThread(00000000, 00000000, 005C798B, 00000000, 00000000, 007EFB2C) ret: 000000EC [217] [2174]
01:30:00:367:870  challen~.exe 005C6B74 0FAC VirtualProtect(0049D410: "QPR", 0000B158, 00000040, 007EFEE0) ret: 00000001 [18] [189]
01:30:00:370:006  challen~.exe 005D424D 0FAC VirtualProtect(0049D000, 00001000, 00000040, 007EFACC) ret: 00000001 [62] [627]
01:30:00:370:121  challen~.exe 0049D476 0FAC GetStartupInfoW(007EFF0C) ret: 00000000 [2] [29]
01:30:00:370:414  challen~.exe 004A06B3 0FAC GetModuleHandleW(004038B4: "KERNEL32.DLL") ret: 766F0000 [10] [109]
01:30:00:370:448  challen~.exe 004A06D7 0FAC GetProcAddress(766F0000, 004038A8: "FlsAlloc") ret: 76709B90 [1860] [18601]
01:30:00:372:356  challen~.exe 004A06EB 0FAC GetProcAddress(766F0000, 0040389C: "FlsGetValue") ret: 767055D0 [5] [55]
01:30:00:372:377  challen~.exe 004A06FF 0FAC GetProcAddress(766F0000, 00403890: "FlsSetValue") ret: 76709320 [2] [24]
01:30:00:372:395  challen~.exe 004A0713 0FAC GetProcAddress(766F0000, 00403888: "FlsFree") ret: 76712920 [1] [19]
01:30:00:372:413  challen~.exe 004A076E 0FAC TlsAlloc() ret: 00000003 [2] [26]
01:30:00:372:426  challen~.exe 004A0790 0FAC TlsSetValue(00000003, 767055D0) ret: 00000001 [1] [15]
01:30:00:372:669  challen~.exe 004A9AB9 0FAC InitializeCriticalSectionAndSpinCount(005474D8, 00000FA0) ret: 00000001 [3] [35]
01:30:00:372:692  challen~.exe 004A9AB9 0FAC InitializeCriticalSectionAndSpinCount(005474F0, 00000FA0) ret: 00000001 [1] [15]
01:30:00:372:707  challen~.exe 004A9AB9 0FAC InitializeCriticalSectionAndSpinCount(00547508, 00000FA0) ret: 00000001 [1] [15]
01:30:00:372:722  challen~.exe 004A9AB9 0FAC InitializeCriticalSectionAndSpinCount(00547520, 00000FA0) ret: 00000001 [1] [14]
01:30:00:372:737  challen~.exe 004A9AB9 0FAC InitializeCriticalSectionAndSpinCount(00547538, 00000FA0) ret: 00000001 [1] [14]
01:30:00:372:751  challen~.exe 004A9AB9 0FAC InitializeCriticalSectionAndSpinCount(00547550, 00000FA0) ret: 00000001 [1] [14]
01:30:00:372:766  challen~.exe 004A9AB9 0FAC InitializeCriticalSectionAndSpinCount(00547568, 00000FA0) ret: 00000001 [1] [14]
01:30:00:372:781  challen~.exe 004A9AB9 0FAC InitializeCriticalSectionAndSpinCount(00547580, 00000FA0) ret: 00000001 [1] [14]
01:30:00:372:795  challen~.exe 004A9AB9 0FAC InitializeCriticalSectionAndSpinCount(00547598, 00000FA0) ret: 00000001 [1] [14]
01:30:00:372:810  challen~.exe 004A9AB9 0FAC InitializeCriticalSectionAndSpinCount(005475B0, 00000FA0) ret: 00000001 [1] [15]
01:30:00:372:825  challen~.exe 004A9AB9 0FAC InitializeCriticalSectionAndSpinCount(005475C8, 00000FA0) ret: 00000001 [1] [15]
01:30:00:372:840  challen~.exe 004A9AB9 0FAC InitializeCriticalSectionAndSpinCount(005475E0, 00000FA0) ret: 00000001 [1] [14]
01:30:00:372:916  challen~.exe 004A9AB9 0FAC InitializeCriticalSectionAndSpinCount(005475F8, 00000FA0) ret: 00000001 [1] [16]
01:30:00:372:931  challen~.exe 004A9AB9 0FAC InitializeCriticalSectionAndSpinCount(00547610, 00000FA0) ret: 00000001 [1] [14]
01:30:00:372:946  challen~.exe 004A9AB9 0FAC InitializeCriticalSectionAndSpinCount(00547628, 00000FA0) ret: 00000001 [1] [15]
01:30:00:372:965  challen~.exe 004A093D 0FAC GetModuleHandleW(004038B4: "KERNEL32.DLL") ret: 766F0000 [6] [66]
01:30:00:372:984  challen~.exe 004A09A4 0FAC InterlockedIncrement(004C9968) ret: 00000001 [1] [18]
01:30:00:373:003  challen~.exe 004A6FE0 0FAC InterlockedIncrement(004C9FF8) ret: 00000002 [1] [18]
01:30:00:373:021  challen~.exe 004A70EB 0FAC InterlockedIncrement(004C9F44) ret: 00000001 [1] [18]
01:30:00:373:034  challen~.exe 004A0884 0FAC GetCurrentThreadId() ret: 00000FAC [45] [454]
01:30:00:373:092  challen~.exe 004A4442 0FAC GetStartupInfoW(007EFE94) ret: 00000000 [2] [22]
01:30:00:373:114  challen~.exe 004A475E 0FAC GetStdHandle(FFFFFFF6) ret: 00000000 [2] [20]
01:30:00:373:127  challen~.exe 004A475E 0FAC GetStdHandle(FFFFFFF5) ret: 00000000 [1] [13]
01:30:00:373:139  challen~.exe 004A475E 0FAC GetStdHandle(FFFFFFF4) ret: 00000000 [1] [13]
01:30:00:373:151  challen~.exe 004A4839 0FAC SetHandleCount(00000020) ret: 00000020 [1] [15]
01:30:00:373:164  challen~.exe 0049D4EA 0FAC GetCommandLineW() ret: 00A45906 [1] [16]
01:30:00:373:366  challen~.exe 004A5A0E 0FAC GetEnvironmentStringsW() ret: 00A71F90 [6] [65]
01:30:00:373:392  challen~.exe 004A5AA2 0FAC FreeEnvironmentStringsW(00A71F90: "=::=::\") ret: 00000001 [2] [28]
01:30:00:373:408  challen~.exe 004A5639 0FAC GetModuleFileNameW(00000000, 00546C68, 00000104) ret: 0000002E [1] [18]
01:30:00:373:457  challen~.exe 0049F00D 0FAC IsProcessorFeaturePresent(0000000A) ret: 00000001 [2] [29]
01:30:00:373:472  challen~.exe 004A4FED 0FAC IsProcessorFeaturePresent(0000000A) ret: 00000001 [1] [17]
01:30:00:373:485  challen~.exe 004A0662 0FAC TlsGetValue(00000003) ret: 767055D0 [1] [18]
01:30:00:373:499  challen~.exe 004A0662 0FAC TlsGetValue(00000003) ret: 767055D0 [1] [11]
01:30:00:373:511  challen~.exe 004A0662 0FAC TlsGetValue(00000003) ret: 767055D0 [1] [13]
01:30:00:373:523  challen~.exe 004A6730 0FAC GetACP() ret: 000004E4 [1] [18]
01:30:00:373:535  challen~.exe 004A0662 0FAC TlsGetValue(00000003) ret: 767055D0 [1] [13]
01:30:00:373:548  challen~.exe 004A696F 0FAC IsValidCodePage(000004E4) ret: 00000001 [1] [15]
01:30:00:373:560  challen~.exe 004A6989 0FAC GetCPInfo(000004E4, 007EFE3C) ret: 00000001 [2] [22]
01:30:00:373:577  challen~.exe 004A6C89 0FAC GetCPInfo(000004E4, 007EF900: "<<Lw") ret: 00000001 [1] [16]
01:30:00:373:595  challen~.exe 004A0662 0FAC TlsGetValue(00000003) ret: 767055D0 [1] [14]
01:30:00:373:608  challen~.exe 004AF7A7 0FAC MultiByteToWideChar(000004E4, 00000001, 007EF918, 00000100, 00000000, 00000000) ret: 00000100 [9] [96]
01:30:00:373:645  challen~.exe 004AF834 0FAC MultiByteToWideChar(000004E4, 00000001, 007EF918, 00000100, 02CD12A0, 00000100) ret: 00000100 [2] [24]
01:30:00:373:672  challen~.exe 004AF853 0FAC GetStringTypeW(00000001, 02CD12A0, 00000100, 007EFC20) ret: 00000001 [3] [30]
01:30:00:373:695  challen~.exe 004A0662 0FAC TlsGetValue(00000003) ret: 767055D0 [1] [14]
01:30:00:373:708  challen~.exe 004AEF07 0FAC MultiByteToWideChar(000004E4, 00000001, 007EF918, 00000100, 00000000, 00000000) ret: 00000100 [1] [15]
01:30:00:373:734  challen~.exe 004AEF89 0FAC MultiByteToWideChar(000004E4, 00000001, 007EF918, 00000100, 02CD12A0, 00000100) ret: 00000100 [1] [17]
01:30:00:373:761  challen~.exe 004AEFB1 0FAC LCMapStringW(00000000, 00000100, 02CD12A0, 00000100, 00000000, 00000000) ret: 00000100 [2] [24]
01:30:00:373:788  challen~.exe 004AF08F 0FAC LCMapStringW(00000000, 00000100, 02CD12A0, 00000100, 02CD14D8, 00000100) ret: 00000100 [3] [30]
01:30:00:373:817  challen~.exe 004AF0E8 0FAC WideCharToMultiByte(000004E4, 00000000, 02CD14D8, 00000100, 007EFB20, 00000100, 00000000, 00000000) ret: 00000100 [2] [28]
01:30:00:373:854  challen~.exe 004A0662 0FAC TlsGetValue(00000003) ret: 767055D0 [1] [14]
01:30:00:373:866  challen~.exe 004AEF07 0FAC MultiByteToWideChar(000004E4, 00000001, 007EF918, 00000100, 00000000, 00000000) ret: 00000100 [1] [14]
01:30:00:373:893  challen~.exe 004AEF89 0FAC MultiByteToWideChar(000004E4, 00000001, 007EF918, 00000100, 02CD12A0, 00000100) ret: 00000100 [1] [17]
01:30:00:373:919  challen~.exe 004AEFB1 0FAC LCMapStringW(00000000, 00000200, 02CD12A0, 00000100, 00000000, 00000000) ret: 00000100 [1] [16]
01:30:00:373:945  challen~.exe 004AF08F 0FAC LCMapStringW(00000000, 00000200, 02CD12A0, 00000100, 02CD14D8, 00000100) ret: 00000100 [2] [29]
01:30:00:373:973  challen~.exe 004AF0E8 0FAC WideCharToMultiByte(000004E4, 00000000, 02CD14D8, 00000100, 007EFA20, 00000100, 00000000, 00000000) ret: 00000100 [1] [18]
01:30:00:374:006  challen~.exe 004A64D6 0FAC InterlockedDecrement(004C9968) ret: 00000000 [1] [17]
01:30:00:374:019  challen~.exe 004A650D 0FAC InterlockedIncrement(02CD1048) ret: 00000001 [1] [16]
01:30:00:374:032  challen~.exe 004A65FD 0FAC InterlockedDecrement(004C9968) ret: FFFFFFFF [1] [14]
01:30:00:374:044  challen~.exe 004A6630 0FAC InterlockedIncrement(02CD1048) ret: 00000002 [1] [15]
01:30:00:374:056  challen~.exe 004A5080 0FAC SetUnhandledExceptionFilter(004A5000) ret: 00000000 [23] [233]
01:30:00:374:093  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [40] [402]
01:30:00:374:160  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [12] [127]
01:30:00:374:512  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [23] [236]
01:30:00:374:579  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [32] [326]
01:30:00:374:636  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [6] [60]
01:30:00:374:659  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [13] [131]
01:30:00:374:693  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [49]
01:30:00:374:715  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [11] [113]
01:30:00:374:752  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [5] [54]
01:30:00:374:773  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [11] [116]
01:30:00:374:803  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [40]
01:30:00:374:818  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [82]
01:30:00:374:842  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:374:857  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [76]
01:30:00:374:880  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [37]
01:30:00:374:896  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [78]
01:30:00:374:919  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:374:934  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [10] [100]
01:30:00:374:960  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [37]
01:30:00:374:975  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [80]
01:30:00:374:998  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:375:013  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [78]
01:30:00:375:037  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [39]
01:30:00:375:053  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [78]
01:30:00:375:079  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [44]
01:30:00:375:095  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [40] [407]
01:30:00:375:163  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [6] [69]
01:30:00:375:188  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [16] [165]
01:30:00:375:242  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [7] [73]
01:30:00:375:270  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [15] [150]
01:30:00:375:311  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [7] [74]
01:30:00:375:338  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [15] [150]
01:30:00:375:371  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [46]
01:30:00:375:387  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [9] [93]
01:30:00:375:413  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [39]
01:30:00:375:432  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [9] [95]
01:30:00:375:458  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [42]
01:30:00:375:475  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [9] [97]
01:30:00:375:502  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:375:517  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [89]
01:30:00:375:543  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [37]
01:30:00:375:560  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [11] [111]
01:30:00:375:589  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [43]
01:30:00:375:605  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [10] [101]
01:30:00:375:632  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [41]
01:30:00:375:648  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [12] [126]
01:30:00:375:677  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [40]
01:30:00:375:694  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [9] [96]
01:30:00:375:720  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [45]
01:30:00:375:740  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [11] [115]
01:30:00:375:768  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [40]
01:30:00:375:784  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [89]
01:30:00:375:809  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [45]
01:30:00:375:826  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [10] [104]
01:30:00:375:854  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [48]
01:30:00:375:871  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [9] [98]
01:30:00:375:899  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [5] [52]
01:30:00:375:916  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [9] [97]
01:30:00:375:942  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [39]
01:30:00:375:958  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [88]
01:30:00:375:983  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [41]
01:30:00:375:999  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [80]
01:30:00:376:024  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [46]
01:30:00:376:040  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [89]
01:30:00:376:066  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [37]
01:30:00:376:103  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [14] [148]
01:30:00:376:137  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [5] [50]
01:30:00:376:154  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [9] [97]
01:30:00:376:180  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [44]
01:30:00:376:274  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [16] [163]
01:30:00:376:317  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [8] [81]
01:30:00:376:338  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [11] [115]
01:30:00:376:365  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:376:381  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [76]
01:30:00:376:404  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [39]
01:30:00:376:420  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [81]
01:30:00:376:444  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [37]
01:30:00:376:459  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [82]
01:30:00:376:484  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [37]
01:30:00:376:500  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [84]
01:30:00:376:524  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [37]
01:30:00:376:539  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [11] [112]
01:30:00:376:567  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:376:582  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [81]
01:30:00:376:606  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:376:621  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [79]
01:30:00:376:645  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:376:661  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [78]
01:30:00:376:685  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [37]
01:30:00:376:700  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [86]
01:30:00:376:725  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:376:740  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [80]
01:30:00:376:764  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [40]
01:30:00:376:781  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [87]
01:30:00:376:806  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [39]
01:30:00:376:822  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [12] [129]
01:30:00:376:849  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:376:862  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:376:883  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:376:897  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:376:918  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:376:933  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:376:954  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:376:968  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [11] [114]
01:30:00:376:994  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:377:008  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:377:028  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:377:042  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:377:063  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:377:077  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:377:097  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:377:119  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [81]
01:30:00:377:142  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:377:156  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:377:176  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:377:190  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:377:211  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:377:225  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:377:246  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:377:259  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:377:280  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:377:294  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:377:315  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:377:329  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:377:350  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:377:364  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:377:384  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:377:398  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:377:419  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:377:433  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:377:454  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:377:468  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:377:489  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:377:502  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:377:523  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:377:537  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:377:560  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:377:575  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:377:629  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [5] [53]
01:30:00:377:646  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [11] [117]
01:30:00:377:674  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [38]
01:30:00:377:690  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [80]
01:30:00:377:713  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:377:729  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:377:752  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [37]
01:30:00:377:767  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [77]
01:30:00:377:790  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [11] [113]
01:30:00:377:989  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [24] [247]
01:30:00:378:035  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [11] [112]
01:30:00:378:057  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [82]
01:30:00:378:080  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [37]
01:30:00:378:094  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:378:116  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:378:134  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [71]
01:30:00:378:155  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:378:169  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [69]
01:30:00:378:191  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:378:204  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [69]
01:30:00:378:225  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:378:239  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [69]
01:30:00:378:260  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:378:274  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:378:296  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:378:309  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:378:330  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:378:344  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [72]
01:30:00:378:365  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:378:379  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:378:400  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:378:414  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [11] [115]
01:30:00:378:440  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:378:454  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:378:474  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:378:488  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:378:509  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:378:523  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:378:544  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:378:557  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:378:589  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [47]
01:30:00:378:605  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [9] [96]
01:30:00:378:629  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [33]
01:30:00:378:643  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:378:664  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:378:678  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:378:699  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:378:713  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:378:734  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:378:747  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:378:768  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:378:782  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:378:803  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:378:817  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [69]
01:30:00:378:838  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:378:851  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:378:872  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:378:888  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:378:909  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:378:923  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:378:944  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:378:957  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:378:978  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:378:992  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:379:013  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:379:027  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:379:047  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:379:061  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:379:082  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:379:095  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:379:116  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:379:130  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:379:151  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:379:164  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:379:185  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:379:199  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:379:220  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:379:233  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:379:254  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:379:268  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:379:289  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:379:302  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:379:323  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:379:337  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:379:358  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:379:371  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:379:392  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:379:406  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:379:427  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:379:440  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:379:461  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:379:475  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:379:496  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:379:509  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [69]
01:30:00:379:530  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:379:544  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [19] [199]
01:30:00:379:582  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [5] [54]
01:30:00:379:600  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [11] [110]
01:30:00:379:665  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [44]
01:30:00:379:681  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [9] [97]
01:30:00:379:708  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:379:722  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [76]
01:30:00:379:744  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [33]
01:30:00:379:758  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [70]
01:30:00:379:779  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:379:793  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:379:813  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:379:827  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:379:848  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:379:862  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:379:883  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:379:897  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:379:917  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:379:931  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:379:952  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:379:966  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:379:987  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:380:000  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:380:021  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:380:035  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:380:056  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:380:070  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:380:090  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:380:104  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:380:125  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:380:138  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:380:159  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:380:173  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:380:194  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:380:208  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:380:228  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:380:242  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:380:263  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:380:277  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:380:297  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:380:311  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:380:332  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:380:346  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:380:366  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:380:380  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:380:403  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:380:417  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:380:437  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:380:451  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:380:472  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:380:486  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:380:506  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:380:520  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:380:541  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:380:555  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [65]
01:30:00:380:575  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:380:589  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:380:610  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:380:623  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:380:644  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:380:658  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:380:678  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:380:692  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:380:713  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:380:727  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:380:747  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:380:761  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [65]
01:30:00:380:782  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:380:795  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:380:816  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:380:830  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:380:851  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:380:864  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:380:885  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:380:899  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:380:919  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:380:933  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:380:954  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:380:968  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:380:988  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:381:002  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [71]
01:30:00:381:023  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:381:037  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:381:091  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [10] [109]
01:30:00:381:116  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [11] [113]
01:30:00:381:143  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [37]
01:30:00:381:159  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [77]
01:30:00:381:184  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:381:199  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [76]
01:30:00:381:223  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:381:238  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [76]
01:30:00:381:261  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:381:276  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:381:300  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [40]
01:30:00:381:316  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:381:337  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:381:351  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:381:372  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:381:386  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:381:406  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:381:420  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:381:441  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:381:455  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:381:475  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:381:489  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:381:510  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:381:524  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:381:544  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:381:558  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:381:579  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:381:593  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:381:613  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:381:627  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:381:648  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:381:662  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:381:682  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:381:696  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:381:717  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:381:730  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:381:751  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:381:765  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:381:786  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:381:800  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:381:820  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:381:834  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:381:855  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:381:868  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:381:889  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:381:903  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:381:925  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:381:941  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:381:964  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:381:979  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:382:002  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:382:017  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:382:072  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [5] [53]
01:30:00:382:090  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [11] [117]
01:30:00:382:118  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [37]
01:30:00:382:133  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [80]
01:30:00:382:157  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:382:172  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [76]
01:30:00:382:195  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:382:210  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [76]
01:30:00:382:233  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:382:249  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:382:271  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:382:287  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:382:310  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:382:325  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:382:348  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:382:364  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:382:387  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:382:402  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [15] [150]
01:30:00:382:431  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:382:445  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:382:466  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:382:479  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:382:500  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:382:514  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:382:534  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:382:548  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:382:568  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:382:582  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:382:603  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:382:616  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:382:637  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:382:651  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:382:671  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:382:685  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:382:706  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:382:722  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:382:743  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:382:757  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:382:778  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:382:792  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:382:812  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:382:826  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:382:847  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:382:860  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:382:881  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:382:895  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:382:915  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:382:929  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:382:950  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:382:963  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:382:984  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:382:998  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:383:030  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [5] [54]
01:30:00:383:047  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [9] [97]
01:30:00:383:070  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:383:084  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [71]
01:30:00:383:105  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:383:119  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [9] [98]
01:30:00:383:143  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:383:157  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:383:178  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:383:192  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:383:212  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:383:226  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:383:247  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:383:261  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:383:281  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:383:295  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:383:316  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:383:329  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:383:350  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:383:364  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:383:384  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:383:398  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:383:419  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:383:432  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:383:453  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:383:468  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:383:489  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:383:503  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:383:524  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:383:537  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:383:558  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:383:572  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:383:592  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:383:606  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:383:627  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:383:640  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [65]
01:30:00:383:661  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:383:675  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:383:695  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:383:709  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:383:730  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:383:743  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:383:764  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:383:778  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:383:798  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:383:812  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:383:832  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:383:846  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:383:867  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:383:881  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:383:901  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:383:915  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:383:935  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:383:949  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:383:970  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:383:983  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:384:020  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [17] [176]
01:30:00:384:050  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [10] [109]
01:30:00:384:077  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [37]
01:30:00:384:092  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [78]
01:30:00:384:115  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [37]
01:30:00:384:131  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [76]
01:30:00:384:154  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:384:170  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:384:190  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:384:204  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:384:225  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:384:240  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:384:261  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:384:275  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:384:296  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:384:309  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:384:330  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:384:344  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:384:364  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:384:378  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:384:398  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:384:412  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:384:433  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:384:446  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:384:467  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:384:481  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:384:501  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:384:515  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:384:536  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:384:549  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:384:570  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:384:584  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:384:604  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:384:618  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:384:638  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:384:652  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:384:673  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:384:687  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:384:707  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:384:721  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:384:742  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:384:755  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:384:776  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:384:790  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:384:810  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:384:824  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:384:845  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:384:858  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:384:879  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:384:893  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:384:913  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:384:927  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:384:948  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:384:963  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:384:998  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [49]
01:30:00:385:016  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [14] [146]
01:30:00:385:047  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [41]
01:30:00:385:063  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [80]
01:30:00:385:086  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [37]
01:30:00:385:101  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:385:124  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:385:140  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:385:167  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [45]
01:30:00:385:188  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [11] [117]
01:30:00:385:222  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [44]
01:30:00:385:238  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [84]
01:30:00:385:261  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:385:277  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:385:300  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:385:315  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:385:337  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:385:353  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:385:375  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:385:390  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:385:413  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:385:428  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:385:451  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:385:466  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:385:488  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:385:503  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [76]
01:30:00:385:527  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:385:542  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:385:564  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:385:578  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:385:599  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:385:612  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:385:633  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:385:646  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:385:667  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:385:680  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:385:701  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:385:714  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:385:735  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:385:748  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:385:769  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:385:809  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [80]
01:30:00:385:831  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:385:845  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [69]
01:30:00:385:866  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:385:879  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:385:900  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:385:914  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:385:934  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:385:948  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [20] [201]
01:30:00:385:985  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [45]
01:30:00:386:000  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [76]
01:30:00:386:022  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:386:036  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [70]
01:30:00:386:057  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:386:071  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:386:091  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:386:105  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:386:126  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:386:139  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:386:160  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:386:174  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:386:195  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:386:208  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:386:229  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:386:243  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:386:264  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:386:277  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:386:298  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:386:312  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:386:332  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:386:346  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:386:366  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:386:380  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:386:401  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:386:415  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:386:435  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:386:449  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:386:470  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:386:483  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:386:504  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:386:518  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:386:540  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:386:554  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:386:575  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:386:588  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:386:609  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:386:623  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:386:643  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:386:657  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:386:677  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:386:691  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:386:712  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:386:725  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:386:746  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:386:760  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:386:780  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:386:794  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:386:815  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:386:828  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:386:849  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:386:863  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:386:883  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:386:897  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:386:917  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:386:950  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [12] [121]
01:30:00:386:979  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [47]
01:30:00:386:995  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [78]
01:30:00:387:019  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [38]
01:30:00:387:034  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:387:057  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:387:072  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [78]
01:30:00:387:096  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:387:109  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:387:130  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:387:144  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:387:165  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:387:178  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:387:199  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:387:213  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:387:234  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:387:247  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:387:268  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:387:282  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:387:304  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:387:318  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:387:339  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:387:352  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:387:373  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:387:387  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:387:407  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:387:421  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:387:441  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:387:455  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:387:476  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:387:489  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:387:510  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:387:524  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:387:544  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:387:558  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:387:579  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:387:592  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:387:613  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:387:627  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:387:647  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:387:661  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:387:682  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:387:695  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:387:716  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:387:729  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:387:750  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:387:764  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [9] [98]
01:30:00:387:788  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:387:802  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:387:822  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:387:836  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:387:856  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:387:870  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:387:891  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:387:905  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:387:925  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:387:974  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [11] [114]
01:30:00:388:003  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [47]
01:30:00:388:019  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [80]
01:30:00:388:043  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:388:058  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [77]
01:30:00:388:083  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:388:247  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [17] [177]
01:30:00:388:283  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [8] [84]
01:30:00:388:303  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:388:324  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:388:339  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [70]
01:30:00:388:360  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [33]
01:30:00:388:374  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:388:394  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:388:408  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:388:429  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:388:443  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:388:463  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:388:477  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:388:498  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:388:512  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:388:532  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:388:546  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:388:567  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:388:580  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:388:601  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:388:615  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:388:635  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:388:649  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:388:670  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:388:684  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:388:704  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:388:718  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:388:739  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:388:753  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:388:773  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [33]
01:30:00:388:787  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:388:808  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:388:822  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [65]
01:30:00:388:842  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:388:856  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:388:877  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [33]
01:30:00:388:891  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:388:920  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [49]
01:30:00:388:938  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [9] [97]
01:30:00:388:962  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:388:976  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [71]
01:30:00:389:000  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [33]
01:30:00:389:014  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [71]
01:30:00:389:035  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:389:049  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:389:070  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:389:083  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [69]
01:30:00:389:104  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:389:118  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:389:139  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:389:153  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:389:173  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:389:187  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:389:208  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:389:222  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:389:243  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:389:256  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:389:277  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:389:291  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:389:312  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:389:325  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:389:346  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:389:360  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:389:381  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:389:394  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:389:415  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:389:429  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:389:450  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:389:463  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:389:484  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:389:498  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:389:518  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:389:532  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:389:553  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:389:567  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:389:587  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:389:601  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:389:622  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:389:636  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:389:656  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:389:670  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:389:690  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:389:705  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [69]
01:30:00:389:726  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:389:740  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:389:761  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:389:775  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:389:795  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:389:809  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:389:830  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:389:844  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:389:864  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:389:878  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:389:911  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [48]
01:30:00:389:926  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [9] [99]
01:30:00:389:951  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:389:965  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [76]
01:30:00:389:987  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [33]
01:30:00:390:000  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [69]
01:30:00:390:021  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:390:035  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [69]
01:30:00:390:056  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:390:069  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:390:090  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:390:104  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:390:125  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:390:138  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:390:159  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:390:173  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:390:193  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:390:207  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:390:228  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:390:241  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:390:262  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:390:276  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:390:296  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:390:310  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:390:330  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:390:344  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:390:365  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:390:378  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:390:399  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:390:413  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:390:433  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:390:449  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:390:469  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:390:483  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:390:504  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:390:518  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:390:538  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:390:552  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:390:573  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:390:586  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:390:607  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:390:620  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:390:641  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:390:655  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:390:675  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:390:689  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:390:709  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:390:723  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [65]
01:30:00:390:743  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:390:757  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:390:778  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:390:791  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:390:812  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:390:826  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:390:846  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:390:860  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:390:880  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:390:894  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:390:915  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:390:928  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:390:949  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:390:962  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:390:983  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:390:997  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:391:019  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [15] [150]
01:30:00:391:045  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:391:068  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:391:083  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [72]
01:30:00:391:106  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:391:121  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:391:143  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:391:158  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:391:181  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:391:198  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:391:221  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [38]
01:30:00:391:236  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:391:259  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:391:274  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:391:297  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [33]
01:30:00:391:312  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [72]
01:30:00:391:335  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:391:350  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:391:372  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:391:388  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [41] [414]
01:30:00:391:454  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [6] [62]
01:30:00:391:477  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [13] [130]
01:30:00:391:513  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [5] [51]
01:30:00:391:536  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [14] [140]
01:30:00:391:572  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [5] [53]
01:30:00:391:596  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [11] [114]
01:30:00:391:630  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [46]
01:30:00:391:646  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [85]
01:30:00:391:670  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:391:686  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:391:709  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [42]
01:30:00:391:725  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:391:748  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:391:764  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:391:787  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:391:802  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:391:825  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:391:840  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:391:863  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:391:878  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:391:901  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [44]
01:30:00:391:917  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:391:940  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [11] [110]
01:30:00:391:963  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:391:986  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:392:001  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [72]
01:30:00:392:024  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:392:039  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:392:062  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:392:077  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:392:100  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:392:120  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:392:143  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:392:158  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:392:181  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:392:196  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:392:219  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:392:233  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:392:254  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:392:268  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:392:288  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:392:302  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:392:323  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:392:337  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:392:358  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:392:371  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [27] [272]
01:30:00:392:418  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [5] [50]
01:30:00:392:435  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [9] [98]
01:30:00:392:460  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:392:476  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [78]
01:30:00:392:499  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:392:514  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:392:537  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:392:553  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:392:576  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:392:591  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:392:613  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:392:629  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:392:651  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:392:666  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:392:689  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:392:705  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:392:727  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:392:742  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [11] [110]
01:30:00:392:769  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:392:784  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:392:807  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:392:822  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:392:845  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:392:860  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:392:883  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:392:898  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [11] [114]
01:30:00:392:925  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:392:940  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:392:960  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:392:974  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:392:995  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:393:009  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:393:029  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:393:043  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [69]
01:30:00:393:064  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:393:077  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:393:098  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:393:112  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:393:133  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:393:146  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:393:167  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:393:181  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:393:202  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:393:215  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [10] [104]
01:30:00:393:241  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:393:256  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:393:279  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:393:294  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:393:317  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:393:332  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:393:355  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:393:385  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [11] [116]
01:30:00:393:413  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [47]
01:30:00:393:430  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [84]
01:30:00:393:454  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [37]
01:30:00:393:469  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [78]
01:30:00:393:492  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:393:508  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [76]
01:30:00:393:531  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:393:546  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [13] [137]
01:30:00:393:573  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:393:587  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:393:608  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:393:622  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [65]
01:30:00:393:642  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:393:656  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:393:676  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:393:690  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:393:713  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:393:726  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:393:747  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:393:761  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:393:781  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:393:795  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:393:815  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:393:829  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:393:849  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:393:862  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:393:883  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:393:896  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:393:917  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:393:930  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:393:951  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:393:964  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:393:985  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:393:998  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:394:019  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:394:032  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:394:053  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:394:066  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:394:087  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:394:100  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:394:121  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:394:134  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:394:155  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:394:168  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [65]
01:30:00:394:189  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:394:202  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [65]
01:30:00:394:222  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:394:236  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:394:256  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:394:270  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:394:290  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:394:304  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:394:324  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:394:354  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [12] [129]
01:30:00:394:384  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [48]
01:30:00:394:401  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [87]
01:30:00:394:425  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [37]
01:30:00:394:441  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [76]
01:30:00:394:466  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:394:481  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [76]
01:30:00:394:504  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:394:519  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [76]
01:30:00:394:542  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:394:557  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:394:580  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:394:595  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:394:618  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:394:633  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:394:656  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:394:672  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:394:693  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:394:706  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:394:727  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:394:741  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:394:761  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:394:775  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:394:796  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:394:809  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:394:830  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:394:844  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:394:864  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:394:878  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:394:899  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:394:912  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:394:933  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:394:947  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:394:967  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:394:981  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:395:002  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:395:015  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:395:036  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:395:050  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:395:070  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:395:084  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:395:105  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:395:118  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:395:139  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:395:153  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:395:173  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:395:187  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:395:209  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:395:223  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:395:244  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:395:258  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:395:278  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:395:292  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:395:312  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [13] [133]
01:30:00:395:338  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [9] [97]
01:30:00:395:363  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [37]
01:30:00:395:377  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [71]
01:30:00:395:398  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [33]
01:30:00:395:412  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [71]
01:30:00:395:433  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:395:447  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:395:468  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:395:481  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:395:502  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:395:516  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:395:536  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:395:550  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:395:571  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:395:584  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:395:605  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:395:619  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:395:639  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:395:653  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:395:674  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:395:687  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:395:708  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:395:722  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:395:742  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:395:756  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:395:777  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:395:790  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:395:811  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:395:825  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:395:846  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:395:859  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:395:880  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:395:893  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:395:914  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:395:928  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:395:951  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:395:965  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:395:985  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:395:999  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:396:020  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:396:033  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:396:054  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:396:068  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:396:088  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:396:102  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:396:123  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:396:136  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:396:157  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:396:171  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:396:191  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:396:205  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:396:226  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:396:239  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:396:260  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:396:274  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:396:304  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [47]
01:30:00:396:320  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [9] [97]
01:30:00:396:343  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:396:358  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [69]
01:30:00:396:378  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:396:392  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:396:413  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:396:426  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:396:447  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:396:461  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:396:481  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:396:495  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:396:516  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:396:529  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:396:550  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:396:563  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:396:584  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:396:597  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:396:618  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:396:632  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:396:652  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:396:667  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [70]
01:30:00:396:688  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:396:702  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:396:723  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:396:736  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:396:757  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:396:771  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:396:791  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:396:805  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:396:825  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:396:839  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:396:860  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:396:873  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [69]
01:30:00:396:894  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:396:908  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:396:928  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:396:942  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:396:963  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:396:976  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:396:997  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:397:011  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:397:031  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:397:045  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:397:065  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:397:079  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:397:100  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:397:113  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:397:134  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:397:148  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:397:168  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:397:182  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:397:203  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:397:216  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:397:237  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:397:250  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:397:287  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [6] [63]
01:30:00:397:306  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [12] [125]
01:30:00:397:334  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [39]
01:30:00:397:349  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [11] [112]
01:30:00:397:376  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:397:391  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:397:414  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:397:431  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:397:454  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:397:469  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:397:492  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [44]
01:30:00:397:507  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:397:527  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:397:541  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:397:561  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:397:575  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:397:595  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:397:609  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:397:630  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:397:643  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:397:664  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:397:677  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:397:698  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:397:712  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:397:732  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:397:746  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:397:766  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:397:780  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:397:803  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:397:818  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:397:841  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:397:856  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:397:878  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:397:893  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:397:916  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:397:931  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:397:954  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:397:969  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:397:992  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:398:007  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:398:030  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:398:045  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:398:067  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:398:083  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:398:105  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:398:120  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:398:143  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:398:158  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:398:181  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:398:253  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [86]
01:30:00:398:311  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [7] [77]
01:30:00:398:331  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [12] [122]
01:30:00:398:360  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [38]
01:30:00:398:375  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [82]
01:30:00:398:564  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [11] [111]
01:30:00:398:587  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [15] [158]
01:30:00:398:617  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:398:631  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:398:653  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [33]
01:30:00:398:667  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [69]
01:30:00:398:688  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:398:701  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [70]
01:30:00:398:723  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:398:736  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:398:757  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:398:771  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:398:792  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:398:806  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [69]
01:30:00:398:827  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:398:841  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:398:861  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:398:875  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:398:896  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:398:909  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:398:930  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:398:944  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:398:964  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:398:978  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:398:999  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:399:012  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:399:033  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:399:047  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:399:067  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:399:081  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:399:102  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:399:115  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:399:136  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:399:150  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:399:170  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:399:184  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:399:205  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:399:222  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:399:243  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:399:271  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [12] [121]
01:30:00:399:300  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [48]
01:30:00:399:316  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [78]
01:30:00:399:339  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:399:355  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:399:378  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:399:393  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:399:416  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:399:431  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [83]
01:30:00:399:453  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:399:467  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:399:487  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:399:501  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:399:522  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:399:535  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:399:556  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:399:570  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:399:590  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:399:604  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:399:624  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:399:638  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:399:659  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:399:672  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:399:693  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:399:707  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:399:727  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:399:741  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:399:762  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:399:775  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:399:796  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:399:810  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:399:830  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:399:844  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:399:864  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:399:878  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:399:899  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:399:912  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:399:933  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:399:947  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:399:969  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:399:983  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:400:004  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:400:017  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:400:038  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:400:052  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:400:072  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:400:086  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:400:107  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:400:120  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:400:141  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:400:155  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:400:175  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:400:189  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:400:210  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:400:223  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:400:256  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [48]
01:30:00:400:271  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [9] [93]
01:30:00:400:295  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [33]
01:30:00:400:309  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [72]
01:30:00:400:330  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:400:343  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [70]
01:30:00:400:364  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:400:378  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [69]
01:30:00:400:399  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:400:413  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:400:433  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:400:447  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:400:468  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:400:482  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:400:503  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:400:516  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:400:537  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:400:551  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:400:572  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:400:585  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:400:606  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:400:620  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:400:640  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:400:654  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:400:675  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:400:689  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:400:711  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:400:725  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:400:746  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:400:760  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:400:780  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:400:794  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:400:814  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:400:828  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:400:849  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:400:862  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:400:883  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:400:897  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:400:918  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:400:931  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:400:952  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:400:966  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:400:986  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:401:000  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:401:020  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:401:034  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:401:055  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:401:068  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:401:089  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:401:102  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:401:123  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:401:137  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:401:157  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:401:171  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:401:191  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:401:205  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:401:225  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:401:257  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [10] [105]
01:30:00:401:286  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [48]
01:30:00:401:303  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [83]
01:30:00:401:327  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [40]
01:30:00:401:343  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [78]
01:30:00:401:366  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:401:392  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [11] [112]
01:30:00:401:420  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [49]
01:30:00:401:437  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [11] [114]
01:30:00:401:462  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:401:477  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [72]
01:30:00:401:500  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [33]
01:30:00:401:514  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [69]
01:30:00:401:535  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:401:549  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [69]
01:30:00:401:570  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:401:583  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:401:604  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:401:618  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:401:638  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:401:652  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:401:673  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:401:686  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:401:707  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:401:721  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:401:741  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:401:755  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:401:775  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:401:789  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:401:810  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:401:823  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:401:844  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:401:858  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:401:878  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:401:892  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:401:912  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:401:926  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:401:947  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:401:960  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:401:982  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:401:997  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:402:020  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:402:035  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:402:058  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [33]
01:30:00:402:073  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:402:096  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:402:111  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:402:134  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:402:149  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:402:172  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [33]
01:30:00:402:187  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:402:210  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:402:237  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [11] [111]
01:30:00:402:266  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [47]
01:30:00:402:283  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [11] [111]
01:30:00:402:310  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [37]
01:30:00:402:325  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [78]
01:30:00:402:348  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:402:364  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:402:387  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:402:401  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:402:421  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:402:435  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:402:456  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:402:469  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:402:490  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:402:504  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:402:524  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:402:538  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:402:559  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:402:572  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:402:593  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:402:606  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:402:627  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:402:641  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:402:661  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:402:675  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:402:695  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:402:709  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:402:729  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:402:743  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:402:764  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:402:777  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:402:798  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:402:812  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:402:832  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:402:846  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:402:866  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:402:880  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:402:901  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:402:914  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:402:935  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:402:949  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:402:969  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:402:983  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:403:005  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:403:019  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:403:039  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:403:053  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:403:073  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:403:087  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:403:108  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:403:122  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:403:142  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:403:156  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:403:176  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:403:190  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:403:221  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [47]
01:30:00:403:237  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [9] [98]
01:30:00:403:261  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [37]
01:30:00:403:275  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:403:296  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:403:310  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [70]
01:30:00:403:330  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:403:344  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:403:365  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:403:378  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:403:399  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:403:413  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:403:433  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:403:447  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:403:468  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:403:481  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:403:502  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:403:516  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:403:537  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:403:550  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:403:571  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:403:585  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:403:605  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:403:619  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:403:640  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:403:653  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:403:674  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:403:688  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:403:709  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:403:725  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:403:745  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:403:759  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:403:780  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:403:793  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:403:814  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:403:828  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:403:848  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:403:862  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:403:883  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:403:896  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:403:917  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:403:931  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:403:951  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:403:965  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:403:986  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:403:999  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:404:020  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:404:033  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:404:054  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:404:068  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:404:088  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:404:102  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:404:123  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:404:136  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:404:157  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:404:171  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [24] [245]
01:30:00:404:214  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [5] [50]
01:30:00:404:232  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [10] [100]
01:30:00:404:257  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [37]
01:30:00:404:273  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [78]
01:30:00:404:296  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:404:311  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [76]
01:30:00:404:334  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:404:350  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:404:373  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:404:388  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:404:411  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:404:426  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:404:449  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:404:464  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:404:487  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:404:504  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [76]
01:30:00:404:527  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:404:543  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:404:565  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:404:581  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:404:604  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:404:618  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:404:639  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:404:652  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:404:673  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:404:687  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:404:707  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:404:721  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:404:742  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:404:756  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:404:776  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:404:790  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:404:811  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:404:824  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:404:845  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:404:859  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:404:879  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:404:893  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:404:914  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:404:928  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:404:948  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:404:962  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:404:983  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:404:997  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:405:017  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:405:031  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:405:052  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:405:065  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:405:086  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:405:100  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:405:120  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:405:134  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:405:170  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [6] [62]
01:30:00:405:188  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [10] [107]
01:30:00:405:215  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [38]
01:30:00:405:231  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [77]
01:30:00:405:254  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:405:271  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [79]
01:30:00:405:294  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:405:309  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [77]
01:30:00:405:332  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:405:348  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [76]
01:30:00:405:371  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:405:386  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:405:409  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:405:424  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:405:447  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [46]
01:30:00:405:462  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:405:483  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:405:497  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:405:518  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:405:531  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [69]
01:30:00:405:552  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:405:566  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:405:586  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:405:600  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [69]
01:30:00:405:621  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:405:635  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:405:656  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:405:669  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:405:690  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:405:704  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:405:725  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:405:738  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:405:759  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:405:773  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:405:794  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:405:807  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:405:828  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:405:842  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:405:863  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:405:876  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:405:897  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:405:911  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:405:932  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:405:946  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:405:966  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:405:980  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:406:001  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:406:016  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:406:037  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:406:051  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:406:072  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:406:085  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:406:106  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:406:120  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:406:155  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [5] [52]
01:30:00:406:172  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [10] [107]
01:30:00:406:198  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [37]
01:30:00:406:214  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [78]
01:30:00:406:237  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:406:252  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [77]
01:30:00:406:276  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:406:291  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [88]
01:30:00:406:313  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:406:327  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:406:348  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:406:362  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:406:382  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:406:396  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:406:417  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:406:430  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:406:451  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:406:465  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:406:485  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:406:499  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:406:520  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:406:533  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [69]
01:30:00:406:554  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:406:568  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:406:588  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:406:602  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:406:622  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:406:636  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:406:657  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:406:671  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:406:691  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:406:705  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:406:725  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:406:739  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:406:762  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:406:776  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:406:796  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:406:810  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:406:831  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:406:844  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:406:865  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:406:879  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [9] [95]
01:30:00:406:902  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:406:916  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:406:936  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:406:950  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:406:970  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:406:984  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:407:005  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:407:018  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:407:039  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:407:053  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:407:074  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:407:087  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:407:123  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [48]
01:30:00:407:141  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [20] [207]
01:30:00:407:178  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [40]
01:30:00:407:194  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [81]
01:30:00:407:217  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [37]
01:30:00:407:233  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:407:256  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:407:271  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:407:294  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:407:309  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:407:332  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:407:347  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [86]
01:30:00:407:371  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:407:386  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:407:409  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:407:424  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:407:447  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:407:462  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:407:486  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:407:500  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:407:520  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:407:534  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:407:556  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:407:570  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:407:590  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:407:604  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:407:625  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:407:638  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:407:659  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:407:672  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [82]
01:30:00:407:696  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:407:711  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:407:734  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:407:749  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:407:772  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:407:787  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:407:810  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:407:825  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:407:848  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:407:863  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:407:886  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:407:901  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:407:924  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:407:939  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:407:962  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:407:977  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:408:000  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:408:015  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [76]
01:30:00:408:038  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:408:053  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:408:076  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:408:091  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:408:114  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:408:129  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [76]
01:30:00:408:152  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:408:167  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:408:190  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:408:205  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:408:228  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:408:243  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:408:266  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:408:281  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:408:304  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:408:319  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:408:343  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:408:358  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:408:381  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:408:396  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:408:419  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:408:434  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:408:456  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:408:471  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:408:494  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:408:509  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:408:532  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:408:547  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:408:570  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:408:585  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:408:607  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [33] [330]
01:30:00:408:656  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [12] [120]
01:30:00:408:834  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [12] [126]
01:30:00:408:864  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [22] [227]
01:30:00:408:911  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [47]
01:30:00:408:928  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [9] [95]
01:30:00:408:953  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:408:968  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [78]
01:30:00:408:991  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:409:006  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [76]
01:30:00:409:029  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:409:044  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:409:072  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [41]
01:30:00:409:088  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [82]
01:30:00:409:116  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [47]
01:30:00:409:136  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [86]
01:30:00:409:160  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [37]
01:30:00:409:175  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [76]
01:30:00:409:198  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:409:213  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:409:236  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:409:251  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [76]
01:30:00:409:273  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:409:288  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:409:311  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:409:326  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:409:348  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:409:363  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:409:390  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:409:405  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:409:427  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:409:442  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:409:465  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:409:480  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:409:502  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:409:517  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:409:540  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:409:555  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:409:577  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:409:592  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [35] [356]
01:30:00:409:646  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [5] [54]
01:30:00:409:668  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [10] [107]
01:30:00:409:699  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [49]
01:30:00:409:721  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [10] [109]
01:30:00:409:753  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [5] [55]
01:30:00:409:774  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [10] [103]
01:30:00:409:804  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [47]
01:30:00:409:824  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [10] [103]
01:30:00:409:854  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [5] [53]
01:30:00:409:877  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [11] [110]
01:30:00:409:910  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [5] [54]
01:30:00:409:932  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [12] [124]
01:30:00:409:966  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [5] [53]
01:30:00:409:995  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [11] [116]
01:30:00:410:027  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [5] [52]
01:30:00:410:048  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [10] [107]
01:30:00:410:079  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [41]
01:30:00:410:094  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [80]
01:30:00:410:116  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:410:130  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [69]
01:30:00:410:151  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:410:165  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [84]
01:30:00:410:187  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:410:201  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:410:221  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:410:235  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:410:256  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:410:270  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:410:291  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:410:319  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [9] [90]
01:30:00:410:342  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:410:356  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [76]
01:30:00:410:377  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:410:391  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [72]
01:30:00:410:412  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:410:425  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:410:447  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:410:460  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:410:481  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:410:495  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [69]
01:30:00:410:516  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:410:529  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:410:550  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:410:563  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:410:584  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:410:597  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:410:618  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:410:631  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:410:652  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:410:666  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:410:686  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:410:700  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:410:722  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:410:737  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:410:759  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:410:775  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:410:797  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:410:812  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:410:835  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:410:850  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:410:873  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:410:888  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:410:911  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:410:926  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:410:948  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:410:963  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:410:986  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:411:001  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:411:024  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:411:039  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:411:062  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:411:182  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [13] [131]
01:30:00:411:212  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [5] [50]
01:30:00:411:229  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [77]
01:30:00:411:252  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [37]
01:30:00:411:267  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:411:290  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:411:305  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:411:328  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:411:343  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:411:366  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:411:381  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:411:404  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:411:419  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:411:442  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:411:457  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:411:480  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:411:495  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:411:517  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:411:533  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:411:555  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:411:570  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:411:593  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [38]
01:30:00:411:609  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:411:632  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:411:647  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:411:670  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:411:685  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:411:708  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:411:724  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:411:746  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:411:762  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:411:784  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:411:800  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:411:823  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:411:838  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:411:861  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:411:876  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:411:899  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:411:914  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:411:937  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:411:952  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:411:975  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:411:993  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:412:018  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [5] [50]
01:30:00:412:036  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [82]
01:30:00:412:059  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:412:075  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:412:147  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [7] [73]
01:30:00:412:171  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [15] [152]
01:30:00:412:206  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [41]
01:30:00:412:222  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [83]
01:30:00:412:246  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:412:261  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [77]
01:30:00:412:285  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:412:300  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [11] [115]
01:30:00:412:331  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [44]
01:30:00:412:355  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [10] [103]
01:30:00:412:394  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [45]
01:30:00:412:409  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [76]
01:30:00:412:431  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:412:446  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [69]
01:30:00:412:479  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:412:494  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:412:515  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:412:528  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:412:549  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:412:563  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:412:583  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:412:597  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:412:618  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:412:631  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:412:652  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:412:666  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:412:686  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:412:700  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:412:720  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:412:734  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:412:755  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:412:768  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:412:789  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:412:802  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:412:823  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:412:837  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:412:858  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:412:873  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:412:894  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:412:908  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:412:928  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:412:942  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:412:963  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:412:976  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:412:997  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:413:010  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:413:031  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:413:045  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:413:065  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:413:091  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [10] [103]
01:30:00:413:117  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [43]
01:30:00:413:132  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:413:153  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:413:167  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:413:188  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [33]
01:30:00:413:202  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:413:222  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:413:236  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:413:257  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:413:270  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:413:291  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:413:304  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:413:325  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:413:338  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:413:359  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:413:372  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:413:393  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:413:406  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:413:427  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:413:440  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:413:461  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:413:474  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:413:495  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:413:508  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:413:529  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:413:542  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:413:563  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:413:576  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:413:598  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:413:612  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:413:633  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:413:646  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:413:667  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:413:680  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:413:701  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:413:715  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:413:735  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:413:749  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:413:769  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:413:783  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:413:803  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:413:817  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:413:837  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:413:851  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:413:871  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:413:885  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:413:905  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:413:919  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [65]
01:30:00:413:939  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:413:953  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:413:973  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:413:986  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [65]
01:30:00:414:007  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:414:020  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:414:041  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:414:054  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [17] [177]
01:30:00:414:087  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [44]
01:30:00:414:102  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [78]
01:30:00:414:124  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [33]
01:30:00:414:138  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [70]
01:30:00:414:159  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:414:173  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:414:193  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:414:207  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:414:228  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:414:241  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:414:262  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:414:276  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:414:297  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:414:310  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:414:333  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:414:346  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:414:367  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:414:380  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:414:401  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:414:415  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:414:435  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:414:449  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [65]
01:30:00:414:469  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:414:483  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [65]
01:30:00:414:503  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:414:517  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:414:538  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:414:551  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:414:572  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:414:586  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [65]
01:30:00:414:606  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:414:620  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:414:643  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:414:657  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:414:678  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:414:691  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:414:712  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:414:725  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:414:746  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:414:760  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:414:780  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:414:794  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:414:814  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:414:828  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [65]
01:30:00:414:848  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:414:862  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:414:883  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:414:896  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:414:917  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:414:930  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:414:951  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:414:965  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [65]
01:30:00:414:985  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:414:999  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [65]
01:30:00:415:019  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:415:048  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [24] [244]
01:30:00:415:090  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [47]
01:30:00:415:107  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [78]
01:30:00:415:130  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:415:145  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:415:168  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:415:183  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:415:206  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:415:221  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [72]
01:30:00:415:244  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:415:259  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [72]
01:30:00:415:282  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:415:297  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:415:319  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:415:334  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:415:357  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:415:372  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [72]
01:30:00:415:395  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:415:409  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:415:429  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:415:443  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [65]
01:30:00:415:463  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:415:477  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [65]
01:30:00:415:497  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:415:511  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [65]
01:30:00:415:532  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:415:545  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:415:566  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:415:579  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:415:600  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:415:613  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [65]
01:30:00:415:634  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:415:648  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [65]
01:30:00:415:668  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:415:682  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [65]
01:30:00:415:702  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:415:716  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [65]
01:30:00:415:736  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:415:750  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [65]
01:30:00:415:770  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:415:784  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [65]
01:30:00:415:804  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:415:818  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:415:840  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:415:854  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:415:874  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:415:888  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:415:909  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:415:922  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [65]
01:30:00:415:943  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:415:956  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:415:977  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:415:990  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:416:027  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [6] [64]
01:30:00:416:046  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [11] [112]
01:30:00:416:073  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [38]
01:30:00:416:089  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [76]
01:30:00:416:112  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:416:127  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:416:150  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:416:165  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [15] [154]
01:30:00:416:194  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:416:208  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:416:228  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:416:242  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:416:262  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:416:276  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:416:297  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:416:310  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:416:331  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:416:344  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:416:365  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:416:378  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:416:399  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:416:413  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:416:433  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:416:447  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [65]
01:30:00:416:467  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:416:481  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:416:502  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:416:515  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:416:536  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:416:550  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:416:570  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:416:585  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:416:606  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:416:620  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:416:641  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:416:654  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [65]
01:30:00:416:675  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:416:688  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:416:709  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:416:722  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:416:743  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:416:757  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:416:777  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:416:791  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:416:811  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:416:825  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [65]
01:30:00:416:846  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:416:859  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:416:880  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:416:893  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:416:914  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:416:928  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [65]
01:30:00:416:951  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:416:965  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:416:998  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [47]
01:30:00:417:017  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [15] [154]
01:30:00:417:048  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [37]
01:30:00:417:064  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [78]
01:30:00:417:087  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:417:102  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [76]
01:30:00:417:125  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:417:140  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:417:163  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:417:178  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:417:201  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:417:216  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:417:239  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:417:253  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:417:273  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:417:287  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:417:308  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:417:321  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:417:342  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:417:357  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:417:378  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:417:391  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:417:412  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:417:426  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:417:446  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:417:460  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:417:480  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:417:494  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:417:515  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:417:528  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:417:549  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:417:563  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:417:583  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:417:597  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:417:620  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:417:635  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:417:658  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:417:673  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:417:696  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:417:711  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:417:734  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:417:749  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:417:772  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:417:787  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:417:810  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:417:825  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:417:848  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:417:863  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:417:886  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:417:901  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:417:923  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:417:938  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:417:976  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [5] [53]
01:30:00:417:994  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [10] [108]
01:30:00:418:021  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [37]
01:30:00:418:037  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [77]
01:30:00:418:060  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:418:075  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:418:098  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:418:113  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:418:136  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:418:152  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [89]
01:30:00:418:175  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:418:188  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:418:209  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:418:222  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:418:243  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:418:257  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:418:277  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:418:291  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:418:311  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:418:325  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:418:345  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:418:359  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:418:379  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:418:393  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:418:413  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:418:427  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:418:447  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:418:460  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:418:481  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:418:494  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:418:515  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:418:528  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:418:549  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:418:562  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:418:583  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:418:596  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:418:617  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:418:631  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [65]
01:30:00:418:651  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:418:664  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:418:685  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:418:699  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:418:719  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:418:733  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:418:753  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:418:766  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:418:787  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:418:801  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [65]
01:30:00:418:821  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:418:835  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:418:855  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:418:870  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:418:891  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:418:905  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:418:925  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:418:939  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:418:959  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:418:999  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [25] [258]
01:30:00:419:050  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [6] [61]
01:30:00:419:073  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [10] [107]
01:30:00:419:121  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [7] [73]
01:30:00:419:145  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [12] [120]
01:30:00:419:361  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [14] [144]
01:30:00:419:388  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [18] [184]
01:30:00:419:422  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [38]
01:30:00:419:438  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [10] [104]
01:30:00:419:464  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:419:478  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [69]
01:30:00:419:499  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:419:513  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:419:533  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:419:547  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:419:568  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:419:582  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [72]
01:30:00:419:606  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:419:620  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:419:641  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:419:654  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:419:675  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:419:689  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:419:709  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:419:723  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:419:743  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:419:757  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:419:777  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:419:791  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:419:812  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:419:826  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:419:846  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:419:860  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:419:880  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:419:894  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:419:917  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:419:932  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:419:982  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [13] [130]
01:30:00:420:008  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [11] [111]
01:30:00:420:034  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [38]
01:30:00:420:050  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [81]
01:30:00:420:073  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:420:089  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [80]
01:30:00:420:112  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:420:127  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [16] [161]
01:30:00:420:157  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:420:171  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [72]
01:30:00:420:192  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:420:206  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:420:226  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:420:240  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:420:261  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:420:274  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:420:295  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:420:309  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:420:329  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:420:343  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:420:364  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:420:377  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:420:398  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:420:412  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:420:432  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:420:446  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:420:466  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:420:480  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:420:501  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:420:514  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:420:535  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:420:549  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:420:569  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:420:583  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:420:604  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:420:618  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:420:638  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:420:652  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:420:672  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:420:686  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:420:708  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:420:722  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:420:742  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:420:756  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:420:777  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:420:790  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:420:811  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:420:825  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:420:845  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:420:859  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:420:879  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:420:893  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:420:914  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:420:927  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:420:948  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:420:962  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:420:982  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:420:996  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:421:016  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:421:030  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:421:051  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:421:064  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:421:085  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:421:099  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:421:119  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:421:133  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:421:153  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:421:167  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:421:187  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:421:201  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:421:222  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:421:235  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:421:256  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:421:270  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:421:290  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:421:304  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:421:324  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:421:338  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:421:358  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:421:372  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:421:393  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:421:406  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:421:428  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:421:442  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:421:483  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [47]
01:30:00:421:501  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [12] [128]
01:30:00:421:529  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [38]
01:30:00:421:545  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [77]
01:30:00:421:568  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:421:583  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [17] [179]
01:30:00:421:620  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [5] [51]
01:30:00:421:637  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [9] [95]
01:30:00:421:662  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [40]
01:30:00:421:678  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [11] [111]
01:30:00:421:703  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:421:717  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [69]
01:30:00:421:738  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [33]
01:30:00:421:752  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:421:772  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [33]
01:30:00:421:786  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:421:807  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:421:821  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:421:841  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:421:855  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:421:875  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [33]
01:30:00:421:889  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:421:910  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [48]
01:30:00:421:926  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:421:952  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:421:967  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:421:990  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:422:005  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:422:028  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:422:043  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:422:066  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:422:081  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:422:103  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:422:119  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:422:141  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:422:156  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:422:179  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:422:194  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:422:217  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:422:231  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:422:256  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:422:271  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:422:294  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:422:309  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:422:331  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:422:346  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [72]
01:30:00:422:368  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:422:384  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:422:406  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:422:421  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:422:459  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [48]
01:30:00:422:478  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [16] [162]
01:30:00:422:510  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [39]
01:30:00:422:525  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [77]
01:30:00:422:548  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:422:563  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:422:586  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:422:601  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:422:624  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:422:639  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:422:662  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:422:677  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:422:700  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:422:714  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [69]
01:30:00:422:735  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:422:749  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:422:769  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:422:783  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:422:803  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:422:817  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:422:837  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:422:851  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [65]
01:30:00:422:871  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:422:885  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [65]
01:30:00:422:906  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:422:919  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:422:940  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:422:953  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:422:974  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:422:988  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:423:008  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:423:022  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:423:044  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:423:058  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:423:078  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:423:092  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:423:113  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:423:126  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:423:147  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:423:161  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:423:181  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:423:195  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:423:215  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:423:229  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:423:250  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:423:264  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:423:284  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:423:298  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:423:318  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:423:332  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:423:353  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:423:366  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:423:387  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:423:401  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:423:432  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [46]
01:30:00:423:447  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [9] [97]
01:30:00:423:471  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:423:485  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [70]
01:30:00:423:506  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:423:520  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [69]
01:30:00:423:541  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:423:554  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:423:575  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:423:589  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:423:609  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:423:623  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:423:643  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:423:657  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:423:677  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:423:690  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:423:711  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:423:724  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:423:745  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:423:830  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [87]
01:30:00:423:854  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:423:868  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:423:889  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:423:903  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [69]
01:30:00:423:924  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:423:938  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:423:959  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:423:973  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:423:993  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:424:007  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:424:028  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:424:042  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:424:062  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:424:076  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:424:097  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:424:111  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:424:131  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:424:145  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:424:165  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:424:179  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [71]
01:30:00:424:200  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:424:214  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:424:235  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:424:249  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:424:269  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:424:283  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:424:304  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:424:318  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:424:341  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:424:357  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [14] [142]
01:30:00:424:387  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:424:419  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [13] [131]
01:30:00:424:455  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [7] [78]
01:30:00:424:480  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [12] [122]
01:30:00:424:515  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [5] [57]
01:30:00:424:537  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [12] [121]
01:30:00:424:572  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [5] [52]
01:30:00:424:589  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [89]
01:30:00:424:613  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:424:629  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [76]
01:30:00:424:652  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:424:670  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [76]
01:30:00:424:693  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:424:708  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:424:731  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:424:746  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:424:775  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [47]
01:30:00:424:796  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [9] [92]
01:30:00:424:820  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:424:835  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [76]
01:30:00:424:858  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:424:873  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:424:896  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:424:911  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:424:933  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:424:949  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:424:971  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:424:986  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:425:009  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:425:024  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:425:047  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:425:062  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:425:084  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:425:099  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:425:122  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:425:137  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:425:160  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:425:175  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:425:197  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:425:212  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:425:235  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:425:250  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:425:272  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:425:288  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:425:310  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:425:325  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:425:348  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:425:363  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:425:405  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [5] [51]
01:30:00:425:422  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [10] [108]
01:30:00:425:449  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [37]
01:30:00:425:464  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [78]
01:30:00:425:487  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:425:508  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [11] [112]
01:30:00:425:538  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [39]
01:30:00:425:554  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [81]
01:30:00:425:578  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:425:593  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:425:616  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:425:631  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:425:653  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:425:668  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:425:691  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:425:706  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:425:729  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:425:744  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:425:767  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [33]
01:30:00:425:782  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:425:804  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:425:820  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [72]
01:30:00:425:842  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:425:857  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:425:880  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:425:895  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:425:918  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:425:933  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:425:956  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:425:971  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:425:993  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [33]
01:30:00:426:008  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [72]
01:30:00:426:031  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:426:046  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:426:069  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [33]
01:30:00:426:084  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:426:106  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:426:121  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:426:144  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:426:159  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:426:182  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:426:197  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [72]
01:30:00:426:220  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [33]
01:30:00:426:236  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:426:256  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:426:270  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:426:290  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:426:304  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:426:325  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:426:339  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:426:392  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [7] [71]
01:30:00:426:411  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [10] [108]
01:30:00:426:438  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [39]
01:30:00:426:453  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [77]
01:30:00:426:477  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [37]
01:30:00:426:492  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:426:515  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:426:530  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:426:553  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:426:568  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:426:591  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:426:606  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:426:629  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:426:644  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:426:667  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:426:682  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:426:705  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:426:720  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:426:743  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:426:758  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [82]
01:30:00:426:782  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:426:799  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [11] [114]
01:30:00:426:837  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [6] [62]
01:30:00:426:862  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [12] [129]
01:30:00:426:892  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [38]
01:30:00:426:907  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [83]
01:30:00:426:931  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:426:946  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:426:972  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:426:987  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:427:010  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:427:025  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:427:048  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:427:063  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:427:085  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:427:101  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:427:123  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [5] [53]
01:30:00:427:140  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:427:162  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:427:176  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:427:197  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:427:210  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:427:231  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:427:245  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:427:265  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:427:279  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:427:299  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:427:313  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:427:345  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [47]
01:30:00:427:361  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [9] [97]
01:30:00:427:385  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [33]
01:30:00:427:399  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [71]
01:30:00:427:420  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [33]
01:30:00:427:434  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:427:455  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:427:469  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:427:489  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:427:503  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:427:524  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:427:537  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:427:558  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:427:572  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:427:593  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:427:606  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:427:627  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:427:641  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:427:661  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:427:675  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:427:696  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:427:710  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:427:730  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:427:744  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:427:764  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:427:778  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:427:799  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:427:813  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:427:833  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:427:847  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:427:868  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:427:881  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:427:903  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:427:917  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:427:937  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:427:951  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:427:972  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:427:986  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:428:006  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:428:020  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:428:040  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:428:054  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:428:075  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:428:088  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:428:109  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:428:123  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:428:143  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:428:157  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:428:177  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:428:191  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:428:212  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:428:225  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:428:246  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:428:260  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:428:280  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:428:294  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:428:327  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [46]
01:30:00:428:342  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [9] [95]
01:30:00:428:366  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [33]
01:30:00:428:380  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [71]
01:30:00:428:401  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:428:415  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [69]
01:30:00:428:436  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:428:449  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:428:470  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:428:484  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:428:504  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:428:518  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:428:539  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:428:553  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:428:573  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:428:587  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:428:608  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:428:621  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:428:644  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:428:657  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:428:678  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:428:692  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:428:712  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:428:726  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:428:747  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:428:760  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:428:781  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:428:795  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:428:815  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:428:829  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:428:850  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:428:863  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:428:884  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:428:898  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:428:918  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:428:932  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:428:952  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:428:966  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:428:987  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:429:000  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:429:021  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:429:035  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:429:055  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:429:069  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:429:090  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:429:103  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:429:124  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:429:138  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:429:158  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:429:172  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:429:193  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:429:206  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:429:230  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:429:244  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:429:264  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:429:278  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:429:298  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:429:333  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [26] [262]
01:30:00:429:376  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [46]
01:30:00:429:392  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [79]
01:30:00:429:419  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [37]
01:30:00:429:434  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [76]
01:30:00:429:457  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:429:472  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:429:495  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:429:679  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [19] [196]
01:30:00:429:719  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [9] [99]
01:30:00:429:740  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:429:762  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:429:776  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [71]
01:30:00:429:797  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [33]
01:30:00:429:811  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:429:831  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:429:845  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:429:866  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:429:880  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:429:900  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:429:914  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:429:935  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:429:949  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:429:970  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:429:983  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:430:004  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:430:018  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:430:038  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:430:052  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:430:073  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:430:087  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:430:107  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:430:121  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [69]
01:30:00:430:142  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:430:156  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:430:177  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:430:191  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [69]
01:30:00:430:211  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:430:225  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:430:246  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:430:260  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:430:280  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:430:309  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [25] [252]
01:30:00:430:351  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [48]
01:30:00:430:372  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [80]
01:30:00:430:398  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [38]
01:30:00:430:413  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:430:436  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [7] [74]
01:30:00:430:454  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:430:475  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:430:489  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:430:510  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:430:524  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:430:545  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:430:558  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:430:579  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:430:593  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:430:614  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:430:628  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:430:648  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:430:662  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:430:683  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:430:697  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:430:717  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:430:731  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:430:752  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:430:765  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [68]
01:30:00:430:786  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:430:800  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:430:821  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:430:834  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:430:855  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:430:869  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:430:890  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:430:903  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:430:924  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:430:938  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:430:958  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:430:972  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:430:992  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:431:006  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:431:026  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [32]
01:30:00:431:040  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:431:061  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:431:074  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [65]
01:30:00:431:094  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:431:110  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [67]
01:30:00:431:130  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:431:144  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:431:165  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:431:178  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:431:199  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [30]
01:30:00:431:212  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:431:232  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:431:246  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:431:266  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:431:280  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [66]
01:30:00:431:319  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [6] [63]
01:30:00:431:338  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [13] [137]
01:30:00:431:367  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [38]
01:30:00:431:383  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [78]
01:30:00:431:406  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:431:421  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [76]
01:30:00:431:456  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [5] [51]
01:30:00:431:472  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [10] [109]
01:30:00:431:499  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [40]
01:30:00:431:515  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [8] [81]
01:30:00:431:538  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:431:553  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [76]
01:30:00:431:576  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [36]
01:30:00:431:592  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:431:614  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:431:630  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [76]
01:30:00:431:652  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:431:668  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:431:690  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:431:706  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:431:728  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:431:744  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:431:766  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:431:782  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:431:804  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:431:819  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:431:846  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:431:862  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [76]
01:30:00:431:885  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:431:900  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:431:923  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:431:940  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:431:962  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:431:978  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:432:000  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [34]
01:30:00:432:015  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:432:038  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:432:053  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:432:076  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:432:091  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:432:114  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:432:129  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [74]
01:30:00:432:152  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:432:167  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [73]
01:30:00:432:190  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [35]
01:30:00:432:205  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [75]
01:30:00:432:228  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [45]
01:30:00:432:243  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [6] [69]
01:30:00:432:263  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [3] [31]
01:30:00:432:291  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [10] [101]
01:30:00:432:327  challen~.exe 0049C3D0 0FAC GetCursorInfo(00000000) ret: 00000000 [4] [48]
01:30:00:432:343  challen~.exe 0049C3DA 0FAC GetMenuItemID(00000000, 00000000) ret: FFFFFFFF [7] [78]
01:30:02:315:343  challen~.exe 0049BF8E 0FAC GlobalAlloc(00000000, 00090EF8) ret: 0097E020 [80] [807]
01:30:02:320:370  challen~.exe 0049BF1D 0FAC GetModuleHandleA(004CA768: "kernel32.dll") ret: 766F0000 [53] [532]
01:30:02:320:455  challen~.exe 0049BF5C 0FAC GetProcAddress(766F0000, 004CA768: "VirtualProtect") ret: 76706DD0 [11] [116]
01:30:02:320:483  challen~.exe 0049BF77 0FAC VirtualProtect(0097E020, 00090EF8, 00000040, 007ED8E4) ret: 00000001 [421] [4217]
01:30:02:383:719  challen~.exe 0097E1C4 0FAC LoadLibraryA(007EBD8C: "kernel32.dll") ret: 766F0000 [70] [702]
01:30:02:383:833  challen~.exe 0097E21C 0FAC GetProcAddress(766F0000, 007EBD8C: "GlobalAlloc") ret: 76707B30 [13] [138]
01:30:02:383:863  challen~.exe 0097E277 0FAC GetProcAddress(766F0000, 007EBD8C: "GetLastError") ret: 76704980 [10] [101]
01:30:02:383:888  challen~.exe 0097E2BE 0FAC GetProcAddress(766F0000, 007EBD8C: "Sleep") ret: 767088A0 [10] [101]
01:30:02:383:914  challen~.exe 0097E319 0FAC GetProcAddress(766F0000, 007EBD8C: "VirtualAlloc") ret: 76706250 [9] [95]
01:30:02:383:938  challen~.exe 0097E3B0 0FAC GetProcAddress(766F0000, 007EBD8C: "CreateToolhelp32Snapshot") ret: 767181B0 [9] [95]
01:30:02:383:963  challen~.exe 0097E41F 0FAC GetProcAddress(766F0000, 007EBD8C: "Module32First") ret: 7674CC10 [9] [95]
01:30:02:383:987  challen~.exe 0097E47A 0FAC GetProcAddress(766F0000, 007EBD8C: "CloseHandle") ret: 76713730 [9] [94]
01:30:02:384:012  challen~.exe 0097E7F1 0FAC CreateToolhelp32Snapshot(00000008, 00000000) ret: 000000F4 [2803] [28031]
01:30:02:386:851  challen~.exe 0097E811 0FAC Module32First(000000F4, 007EBB94) ret: 00000001 [167] [1677]
01:30:02:386:856  KERNEL32.DLL 7674CC5C 0FAC  Module32FirstW(000000F4, 007EB748) ret: 00000001 [161] [1611]
01:30:02:387:798  challen~.exe 0097E4D9 0FAC VirtualAlloc(00000000, 0011A5A0, 00001000, 00000040) ret: 02CE0000 [38] [381]
01:30:02:390:679  challen~.exe 02CE06E8 0FAC LoadLibraryA(007EBA40: "user32") ret: 76E70000 [26] [269]
01:30:02:390:729  challen~.exe 02CE0702 0FAC GetProcAddress(76E70000, 007EBA48: "MessageBoxA") ret: 76EFB370 [22] [224]
01:30:02:390:769  challen~.exe 02CE07A8 0FAC GetProcAddress(76E70000, 007EBA00: "GetMessageExtraInfo") ret: 76EA38B0 [20] [200]
01:30:02:390:804  challen~.exe 02CE07FA 0FAC LoadLibraryA(007EBA54: "kernel32") ret: 766F0000 [19] [198]
01:30:02:390:837  challen~.exe 02CE0831 0FAC GetProcAddress(766F0000, 007EBB4C: "WinExec") ret: 7674F310 [19] [199]
01:30:02:390:872  challen~.exe 02CE089F 0FAC GetProcAddress(766F0000, 007EB8CC: "CreateFileA") ret: 76713980 [19] [192]
01:30:02:390:906  challen~.exe 02CE08DE 0FAC GetProcAddress(766F0000, 007EBB18: "WriteFile") ret: 76713E20 [19] [191]
01:30:02:390:940  challen~.exe 02CE094C 0FAC GetProcAddress(766F0000, 007EB9B8: "CloseHandle") ret: 76713730 [19] [191]
01:30:02:390:978  challen~.exe 02CE09CF 0FAC GetProcAddress(766F0000, 007EB8E8: "CreateProcessA") ret: 76726840 [21] [212]
01:30:02:391:015  challen~.exe 02CE0A60 0FAC GetProcAddress(766F0000, 007EBA74: "GetThreadContext") ret: 76727310 [21] [212]
01:30:02:391:053  challen~.exe 02CE0AD5 0FAC GetProcAddress(766F0000, 007EB9C4: "VirtualAlloc") ret: 76706250 [20] [208]
01:30:02:391:091  challen~.exe 02CE0B58 0FAC GetProcAddress(766F0000, 007EB9A8: "VirtualAllocEx") ret: 76728A80 [26] [263]
01:30:02:391:140  challen~.exe 02CE0BC6 0FAC GetProcAddress(766F0000, 007EB9D4: "VirtualFree") ret: 76706270 [27] [273]
01:30:02:391:191  challen~.exe 02CE0C5E 0FAC GetProcAddress(766F0000, 007EBA60: "ReadProcessMemory") ret: 76727EE0 [27] [276]
01:30:02:391:236  challen~.exe 02CE0CFD 0FAC GetProcAddress(766F0000, 007EB8F8: "WriteProcessMemory") ret: 76728CD0 [21] [216]
01:30:02:391:274  challen~.exe 02CE0D8E 0FAC GetProcAddress(766F0000, 007EB968: "SetThreadContext") ret: 767287B0 [21] [213]
01:30:02:391:312  challen~.exe 02CE0E03 0FAC GetProcAddress(766F0000, 007EB90C: "ResumeThread") ret: 767099D0 [21] [212]
01:30:02:391:350  challen~.exe 02CE0EA9 0FAC GetProcAddress(766F0000, 007EBA14: "WaitForSingleObject") ret: 76713920 [21] [213]
01:30:02:391:388  challen~.exe 02CE0F0C 0FAC GetProcAddress(766F0000, 007EBB24: "GetModuleFileNameA") ret: 76708FF0 [21] [210]
01:30:02:391:426  challen~.exe 02CE0F96 0FAC GetProcAddress(766F0000, 007EB97C: "GetCommandLineA") ret: 76709D50 [20] [207]
01:30:02:391:463  challen~.exe 02CE0FEF 0FAC LoadLibraryA(007EB98C: "ntdll.dll") ret: 77450000 [21] [218]
01:30:02:391:498  challen~.exe 02CE1096 0FAC GetProcAddress(77450000, 007EBA28: "NtUnmapViewOfSection") ret: 774C3E70 [23] [230]
01:30:02:391:538  challen~.exe 02CE113D 0FAC GetProcAddress(77450000, 007EB92C: "NtWriteVirtualMemory") ret: 774C3F70 [21] [211]
01:30:02:391:576  challen~.exe 02CE11CB 0FAC GetProcAddress(76E70000, 007EB944: "RegisterClassExA") ret: 76EAC060 [21] [213]
01:30:02:391:614  challen~.exe 02CE1252 0FAC GetProcAddress(76E70000, 007EB8D8: "CreateWindowExA") ret: 76EB3480 [21] [213]
01:30:02:391:653  challen~.exe 02CE12C4 0FAC GetProcAddress(76E70000, 007EB998: "PostMessageA") ret: 76EAEA20 [28] [284]
01:30:02:391:699  challen~.exe 02CE1308 0FAC GetProcAddress(76E70000, 007EBB54: "GetMessageA") ret: 76EAEB80 [28] [284]
01:30:02:391:748  challen~.exe 02CE1388 0FAC GetProcAddress(76E70000, 007EB91C: "DefWindowProcA") ret: 774E5BD0 [21] [212]
01:30:02:391:786  challen~.exe 02CE13E8 0FAC GetProcAddress(766F0000, 007EBB38: "GetFileAttributesA") ret: 76713B60 [21] [215]
01:30:02:391:824  challen~.exe 02CE146F 0FAC GetProcAddress(766F0000, 007EB958: "GetStartupInfoA") ret: 767119F0 [21] [212]
01:30:02:391:861  challen~.exe 02CE14FD 0FAC GetProcAddress(766F0000, 007EB9E0: "VirtualProtectEx") ret: 76728AE0 [20] [209]
01:30:02:391:898  challen~.exe 02CE1568 0FAC GetProcAddress(766F0000, 007EB9F4: "ExitProcess") ret: 76718190 [21] [213]
01:30:02:391:936  challen~.exe 02CE05EE 0FAC GetFileAttributesA(007EB8B0: "apfHQ") ret: FFFFFFFF [96] [963]
01:30:02:392:047  challen~.exe 02CE05EE 0FAC GetFileAttributesA(007EB8B0: "apfHQ") ret: FFFFFFFF [31] [311]
01:30:02:392:092  challen~.exe 02CE05EE 0FAC GetFileAttributesA(007EB8B0: "apfHQ") ret: FFFFFFFF [32] [325]
01:30:02:392:152  challen~.exe 02CE04F3 0FAC RegisterClassExA(007EB850) ret: 0000C199 [164] [1648]
01:30:02:392:338  challen~.exe 02CE0535 0FAC CreateWindowExA(00000200, 007EB830: "saodkfnosa9uin", 007EB844: "mfoaskdfnoa", 00CF0000, 80000000, 80000000, 000003E8, 000003E8, 00000000, 00000000, 00000000, 00000000) ret: 000303E4 [13557] [135571]
01:30:02:398:836  msvcrt.dll   75B8885F 0FAC  GetStartupInfoW(007EAE50) ret: 00000000 [38] [386]
01:30:02:398:956  RPCRT4.dll   76B5E267 0FAC  InitializeCriticalSection(76BCB9F4) ret: 00000000 [14] [149]
01:30:02:398:979  combase.dll  7651CA9F 0FAC  IsProcessorFeaturePresent(0000000A) ret: 00000001 [8] [87]
01:30:02:399:037  combase.dll  7651CA9F 0FAC  IsProcessorFeaturePresent(0000000A) ret: 00000001 [1] [18]
01:30:02:399:843  uxtheme.dll  751A0B4C 0FAC  GetCurrentProcessId() ret: 00000CA8 [19] [192]
01:30:02:399:868  uxtheme.dll  751A09CD 0FAC  InitializeCriticalSection(751E00F8) ret: 00000000 [7] [72]
01:30:02:399:888  uxtheme.dll  75197AB0 0FAC  GetProcessWindowStation() ret: 000000D8 [14] [141]
01:30:02:399:903  uxtheme.dll  75197ACA 0FAC  GetUserObjectInformationW(000000D8, 00000002, 007EB16C, 00000040, 007EB168) ret: 00000001 [6] [62]
01:30:02:399:909  uxtheme.dll  75197991 0FAC  GetCurrentThreadId() ret: 00000FAC [6] [66]
01:30:02:399:917  uxtheme.dll  75197998 0FAC  GetGUIThreadInfo(00000FAC, 007EB17C) ret: 00000001 [10] [107]
01:30:02:400:852  USER32.dll   76EB8E13 0FAC  DefWindowProcA(000303E4, 00000024, 00000000, 007EB3C4) ret: 00000000 [4] [43]
01:30:02:400:882  USER32.dll   76E9F5C9 0FAC  GetCurrentThreadId() ret: 00000FAC [1] [10]
01:30:02:400:884  uxtheme.dll  7519C030 0FAC  IsWindow(000303E4) ret: 00000001 [1] [15]
01:30:02:400:886  USER32.dll   76E9F5C9 0FAC  GetCurrentThreadId() ret: 00000FAC [1] [11]
01:30:02:400:888  uxtheme.dll  7519C0A9 0FAC  GetWindowLongW(000303E4, FFFFFFFE) ret: 00000000 [0] [9]
01:30:02:400:889  USER32.dll   76EB8E13 0FAC  DefWindowProcA(000303E4, 00000081, 00000000, 007EB3B8) ret: 00000001 [248] [2484]
01:30:02:401:141  USER32.dll   76E9F5C9 0FAC  GetCurrentThreadId() ret: 00000FAC [3] [31]
01:30:02:401:504  USER32.dll   76E9F5C9 0FAC  GetCurrentThreadId() ret: 00000FAC [30] [303]
01:30:02:401:535  uxtheme.dll  7519C030 0FAC  IsWindow(000701DC) ret: 00000001 [13] [138]
01:30:02:401:549  USER32.dll   76E9F5C9 0FAC  GetCurrentThreadId() ret: 00000FAC [6] [65]
01:30:02:401:557  uxtheme.dll  7519C0A9 0FAC  GetWindowLongW(000701DC, FFFFFFFE) ret: 00000000 [6] [68]
01:30:02:402:689  MSCTF.dll    7608F28B 0FAC  InitializeCriticalSection(76118304) ret: 00000000 [2] [29]
01:30:02:402:692  MSCTF.dll    7608F28B 0FAC  InitializeCriticalSection(7611831C) ret: 00000000 [1] [14]
01:30:02:402:694  MSCTF.dll    7608F28B 0FAC  InitializeCriticalSection(76118334) ret: 00000000 [1] [12]
01:30:02:402:697  MSCTF.dll    760A4595 0FAC  GetCurrentThreadId() ret: 00000FAC [1] [10]
01:30:02:402:706  MSCTF.dll    7606F128 0FAC  TlsAlloc() ret: 00000004 [21] [213]
01:30:02:402:728  MSCTF.dll    7606F13C 0FAC  TlsAlloc() ret: 00000005 [1] [10]
01:30:02:402:729  MSCTF.dll    7606F161 0FAC  TlsAlloc() ret: 00000006 [0] [6]
01:30:02:402:797  MSCTF.dll    760790B5 0FAC  TlsGetValue(00000006) ret: 00000000 [1] [15]
01:30:02:402:799  MSCTF.dll    760790DA 0FAC  TlsGetValue(00000005) ret: 00000000 [0] [6]
01:30:02:402:801  MSCTF.dll    760790FB 0FAC  TlsSetValue(00000006, 00A64508) ret: 00000001 [1] [13]
01:30:02:402:843  USER32.dll   76E9F5C9 0FAC  GetCurrentThreadId() ret: 00000FAC [19] [195]
01:30:02:402:912  MSCTF.dll    760790B5 0FAC  TlsGetValue(00000006) ret: 00A64508 [1] [12]
01:30:02:402:916  USER32.dll   76E9F5C9 0FAC  GetCurrentThreadId() ret: 00000FAC [7] [75]
01:30:02:402:924  uxtheme.dll  7519AAAF 0FAC  IsWindow(000701DC) ret: 00000001 [11] [119]
01:30:02:402:950  USER32.dll   76E9F5C9 0FAC  GetCurrentThreadId() ret: 00000FAC [6] [65]
01:30:02:402:957  uxtheme.dll  7519AB27 0FAC  GetWindowLongW(000701DC, FFFFFFFE) ret: 00000000 [11] [112]
01:30:02:402:969  uxtheme.dll  7519AB55 0FAC  IsWindow(000701DC) ret: 00000001 [11] [110]
01:30:02:402:980  USER32.dll   76E9F5C9 0FAC  GetCurrentThreadId() ret: 00000FAC [5] [58]
01:30:02:402:986  uxtheme.dll  7519AC86 0FAC  GetWindowLongW(000701DC, FFFFFFFE) ret: 00000000 [28] [286]
01:30:02:403:016  uxtheme.dll  7519AE59 0FAC  GetClassLongW(000701DC, FFFFFFE0) ret: 0000C026 [18] [183]
01:30:02:403:034  uxtheme.dll  7519B494 0FAC  IsWindow(000701DC) ret: 00000001 [27] [271]
01:30:02:403:062  USER32.dll   76E9F5C9 0FAC  GetCurrentThreadId() ret: 00000FAC [11] [110]
01:30:02:403:073  uxtheme.dll  7519B7DB 0FAC  GetWindowLongW(000701DC, FFFFFFFE) ret: 00000000 [15] [158]
01:30:02:403:089  uxtheme.dll  7519B52C 0FAC  GetWindowLongW(000701DC, FFFFFFF0) ret: 8C000000 [10] [109]
01:30:02:403:100  uxtheme.dll  7519B538 0FAC  GetWindowLongW(000701DC, FFFFFFEC) ret: 00000000 [16] [162]
01:30:02:403:117  uxtheme.dll  7519B544 0FAC  GetClassLongW(000701DC, FFFFFFE0) ret: 0000C026 [16] [161]
01:30:02:403:133  uxtheme.dll  7519B5AB 0FAC  SetWindowLongW(000701DC, FFFFFFFE, FFFFFFFF) ret: 00000000 [13] [133]
01:30:02:403:155  USER32.dll   76E9F5C9 0FAC  GetCurrentThreadId() ret: 00000FAC [11] [112]
01:30:02:403:167  uxtheme.dll  7519C030 0FAC  IsWindow(000701DC) ret: 00000001 [11] [110]
01:30:02:403:178  USER32.dll   76E9F5C9 0FAC  GetCurrentThreadId() ret: 00000FAC [5] [57]
01:30:02:403:184  uxtheme.dll  7519C0A9 0FAC  GetWindowLongW(000701DC, FFFFFFFE) ret: FFFFFFFF [5] [58]
01:30:02:403:190  MSCTF.dll    760790B5 0FAC  TlsGetValue(00000006) ret: 00A64508 [0] [9]
01:30:02:403:197  USER32.dll   76E9F5C9 0FAC  GetCurrentThreadId() ret: 00000FAC [11] [112]
01:30:02:403:208  uxtheme.dll  7519BB96 0FAC  IsWindow(000701DC) ret: 00000001 [10] [109]
01:30:02:403:219  USER32.dll   76E9F5C9 0FAC  GetCurrentThreadId() ret: 00000FAC [10] [108]
01:30:02:403:230  uxtheme.dll  7519BC08 0FAC  GetWindowLongW(000701DC, FFFFFFFE) ret: FFFFFFFF [10] [108]
01:30:02:403:306  MSCTF.dll    760790B5 0FAC  TlsGetValue(00000006) ret: 00A64508 [1] [13]
01:30:02:403:313  MSCTF.dll    760790B5 0FAC  TlsGetValue(00000006) ret: 00A64508 [0] [9]
01:30:02:403:436  MSCTF.dll    760790B5 0FAC  TlsGetValue(00000006) ret: 00A64508 [2] [25]
01:30:02:403:719  MSCTF.dll    76076B7B 0FAC  TlsGetValue(00000006) ret: 00A64508 [1] [18]
01:30:02:404:484  MSCTF.dll    76076F1B 0FAC  LoadIconW(00000000, 00007F00) ret: 0001002B [7] [74]
01:30:02:404:492  MSCTF.dll    76076F26 0FAC  LoadCursorW(00000000, 00007F00) ret: 00010003 [18] [188]
01:30:02:404:512  MSCTF.dll    76076F33 0FAC  RegisterClassExW(007EAB58) ret: 0000C05D [26] [267]
01:30:02:404:539  MSCTF.dll    76076F98 0FAC  LoadCursorW(00000000, 00007F01) ret: 00010005 [8] [81]
01:30:02:404:547  MSCTF.dll    76076FA5 0FAC  RegisterClassExW(007EAB58) ret: 0000C064 [12] [126]
01:30:02:404:561  MSCTF.dll    76076DB0 0FAC  RegisterClipboardFormatW(76057868: "MSIMEService") ret: 0000C04C [3] [33]
01:30:02:404:564  MSCTF.dll    76076DC0 0FAC  RegisterClipboardFormatW(7605784C: "MSIMEUIReady") ret: 0000C04D [7] [75]
01:30:02:404:572  MSCTF.dll    76076DD0 0FAC  RegisterClipboardFormatW(76057820: "MSIMEReconvertRequest") ret: 0000C04E [8] [88]
01:30:02:404:581  MSCTF.dll    76076DE0 0FAC  RegisterClipboardFormatW(76057800: "MSIMEReconvert") ret: 0000C04F [7] [75]
01:30:02:404:589  MSCTF.dll    76076DF0 0FAC  RegisterClipboardFormatW(760577DC: "MSIMEDocumentFeed") ret: 0000C050 [6] [67]
01:30:02:404:595  MSCTF.dll    76076E00 0FAC  RegisterClipboardFormatW(760577B4: "MSIMEQueryPosition") ret: 0000C051 [6] [67]
01:30:02:404:602  MSCTF.dll    76076E10 0FAC  RegisterClipboardFormatW(76057798: "MSIMEModeBias") ret: 0000C052 [6] [66]
01:30:02:404:609  MSCTF.dll    76076E20 0FAC  RegisterClipboardFormatW(76057778: "MSIMEShowImePad") ret: 0000C053 [6] [67]
01:30:02:404:616  MSCTF.dll    76076E30 0FAC  RegisterClipboardFormatW(76057750: "MSIMEMouseOperation") ret: 0000C054 [8] [80]
01:30:02:404:624  MSCTF.dll    76076E40 0FAC  RegisterClipboardFormatW(76057738: "MSIMEKeyMap") ret: 0000C055 [6] [66]
01:30:02:404:634  IMM32.DLL    76C754BC 0FAC  GetClassInfoW(00000000, 00A5A934: "MSCTFIME UI", 007EABD4) ret: 0000C05D [17] [177]
01:30:02:404:641  USER32.dll   76E9CF2E 0FAC   GetClassInfoExW(00000000, 00A5A934: "MSCTFIME UI", 007EAB80) ret: 0000C05D [10] [102]
01:30:02:404:867  USER32.dll   76EB8E13 0FAC  DefWindowProcA(000303E4, 00000083, 00000000, 007EB3A4) ret: 00000000 [729] [7299]
01:30:02:404:873  USER32.dll   76E9F5C9 0FAC   GetCurrentThreadId() ret: 00000FAC [0] [8]
01:30:02:404:874  uxtheme.dll  7519AAAF 0FAC   IsWindow(000303E4) ret: 00000001 [1] [13]
01:30:02:404:875  USER32.dll   76E9F5C9 0FAC   GetCurrentThreadId() ret: 00000FAC [0] [8]
01:30:02:404:876  uxtheme.dll  7519AB27 0FAC   GetWindowLongW(000303E4, FFFFFFFE) ret: 00000000 [0] [9]
01:30:02:404:890  uxtheme.dll  7519AB55 0FAC   IsWindow(000303E4) ret: 00000001 [1] [11]
01:30:02:404:891  USER32.dll   76E9F5C9 0FAC   GetCurrentThreadId() ret: 00000FAC [0] [7]
01:30:02:404:892  uxtheme.dll  7519AC86 0FAC   GetWindowLongW(000303E4, FFFFFFFE) ret: 00000000 [0] [8]
01:30:02:404:893  uxtheme.dll  7519AE59 0FAC   GetClassLongW(000303E4, FFFFFFE0) ret: 0000C199 [2] [21]
01:30:02:404:896  uxtheme.dll  7519B494 0FAC   IsWindow(000303E4) ret: 00000001 [129] [1290]
01:30:02:405:025  USER32.dll   76E9F5C9 0FAC   GetCurrentThreadId() ret: 00000FAC [1] [14]
01:30:02:405:027  uxtheme.dll  7519B7DB 0FAC   GetWindowLongW(000303E4, FFFFFFFE) ret: 00000000 [1] [11]
01:30:02:405:029  uxtheme.dll  7519B52C 0FAC   GetWindowLongW(000303E4, FFFFFFF0) ret: 04CF0000 [1] [10]
01:30:02:405:030  uxtheme.dll  7519B538 0FAC   GetWindowLongW(000303E4, FFFFFFEC) ret: 00000300 [19] [192]
01:30:02:405:049  uxtheme.dll  7519B544 0FAC   GetClassLongW(000303E4, FFFFFFE0) ret: 0000C199 [7] [72]
01:30:02:405:058  uxtheme.dll  75199036 0FAC   GetWindowLongW(000303E4, FFFFFFF8) ret: 00000000 [7] [76]
01:30:02:405:067  uxtheme.dll  75198F47 0FAC   GetClassNameW(000303E4, 007EAFAC, 00000080) ret: 0000000E [15] [153]
01:30:02:405:083  uxtheme.dll  75199B2B 0FAC   IsWindow(000303E4) ret: 00000001 [2] [22]
01:30:02:405:086  uxtheme.dll  75199B8D 0FAC   RemovePropW(000303E4, 0000A912) ret: 00000000 [4] [45]
01:30:02:405:092  uxtheme.dll  7519A330 0FAC   GetWindowThreadProcessId(000303E4, 00000000) ret: 00000FAC [3] [31]
01:30:02:405:094  USER32.dll   76E9D685 0FAC    GetCurrentThreadId() ret: 00000FAC [1] [11]
01:30:02:405:096  uxtheme.dll  7519A337 0FAC   GetThreadDesktop(00000FAC) ret: 000000DC [4] [45]
01:30:02:405:101  uxtheme.dll  7519A356 0FAC   GetUserObjectInformationW(000000DC, 00000002, 007EAE38, 00000208, 00000000) ret: 00000001 [4] [48]
01:30:02:405:339  uxtheme.dll  7519A57E 0FAC   GetDC(00000000) ret: 070109D5 [31] [310]
01:30:02:405:375  uxtheme.dll  7519A59B 0FAC   ReleaseDC(00000000, 070109D5) ret: 00000001 [30] [307]
01:30:02:405:406  uxtheme.dll  75199DE8 0FAC   GetPropW(000303E4, 0000A910) ret: 00000000 [5] [59]
01:30:02:405:412  uxtheme.dll  75199E00 0FAC   GetPropW(000303E4, 0000A911) ret: 00000000 [8] [89]
01:30:02:405:428  uxtheme.dll  75199E13 0FAC   lstrlenW(751761B0: "Window") ret: 00000006 [7] [76]
01:30:02:405:469  uxtheme.dll  751969E9 0FAC   GetCurrentProcessId() ret: 00000CA8 [7] [75]
01:30:02:405:546  uxtheme.dll  7519A075 0FAC   lstrlenW(02E80768: "Window") ret: 00000006 [1] [15]
01:30:02:405:549  uxtheme.dll  7519A605 0FAC   GetPropW(000303E4, 0000A91F) ret: 00000000 [9] [92]
01:30:02:405:561  uxtheme.dll  75197FCD 0FAC   InitializeCriticalSection(02E807B4) ret: 00000000 [1] [13]
01:30:02:405:567  uxtheme.dll  7519B635 0FAC   GetPropW(000303E4, 0000A91C) ret: 00000000 [7] [79]
01:30:02:405:575  uxtheme.dll  751987CE 0FAC   InitializeCriticalSection(02E80CD0) ret: 00000000 [1] [12]
01:30:02:405:577  uxtheme.dll  75198D96 0FAC   GetPropW(000303E4, 0000A91F) ret: 00000000 [1] [16]
01:30:02:405:581  uxtheme.dll  75198853 0FAC   GetWindowLongW(000303E4, FFFFFFEC) ret: 00000300 [6] [65]
01:30:02:405:588  uxtheme.dll  751988E2 0FAC   SetWindowLongW(000303E4, FFFFFFFE, 02E80820: "themewnd") ret: 00000000 [2] [28]
01:30:02:405:592  uxtheme.dll  75199AC9 0FAC   GetPropW(000303E4, 0000A91C) ret: 00000000 [1] [16]
01:30:02:405:606  USER32.dll   76E9F5C9 0FAC  GetCurrentThreadId() ret: 00000FAC [1] [10]
01:30:02:405:607  uxtheme.dll  7519C030 0FAC  IsWindow(000303E4) ret: 00000001 [1] [10]
01:30:02:405:608  USER32.dll   76E9F5C9 0FAC  GetCurrentThreadId() ret: 00000FAC [0] [7]
01:30:02:405:609  uxtheme.dll  7519C0A9 0FAC  GetWindowLongW(000303E4, FFFFFFFE) ret: 02E80820 [0] [7]
01:30:02:405:611  USER32.dll   76EB8E13 0FAC  DefWindowProcA(000303E4, 00000001, 00000000, 007EB3B8) ret: 00000000 [1] [17]
01:30:02:405:613  USER32.dll   76E9F5C9 0FAC  GetCurrentThreadId() ret: 00000FAC [0] [9]
01:30:02:405:614  uxtheme.dll  7519BB96 0FAC  IsWindow(000303E4) ret: 00000001 [0] [8]
01:30:02:405:615  USER32.dll   76E9F5C9 0FAC  GetCurrentThreadId() ret: 00000FAC [0] [8]
01:30:02:405:616  uxtheme.dll  7519BC08 0FAC  GetWindowLongW(000303E4, FFFFFFFE) ret: 02E80820 [0] [7]
01:30:02:405:618  uxtheme.dll  751AD7D5 0FAC  GetWindowRect(000303E4, 007EB14C) ret: 00000001 [1] [14]
01:30:02:405:620  uxtheme.dll  751AD902 0FAC  GetWindow(000303E4, 00000005) ret: 00000000 [7] [79]
01:30:02:405:628  uxtheme.dll  751AD83B 0FAC  GetAncestor(000303E4, 00000001) ret: 00010010 [6] [69]
01:30:02:405:636  uxtheme.dll  751AD84B 0FAC  MapWindowPoints(00000000, 00010010, 007EB14C, 00000002) ret: 00000000 [1] [17]
01:30:02:405:638  uxtheme.dll  751AD871 0FAC  SetWindowPos(000303E4, 00000000, 000000D0, 00000000, 000003E8, 000003C5, 00000417) ret: 00000001 [16] [163]
01:30:02:408:493  challen~.exe 02CE0558 0FAC PostMessageA(000303E4, 00000400, 00000064, 000001F4) ret: 00000001 [30] [301]
01:30:02:408:554  challen~.exe 02CE0577 0FAC GetMessageA(007EB880, 00000000, 00000000, 00000000) ret: 00000001 [763] [7637]
01:30:02:409:356  challen~.exe 02CE0577 0FAC GetMessageA(007EB880, 00000000, 00000000, 00000000) ret: 00000001 [61] [618]
01:30:02:409:441  challen~.exe 02CE0158 0FAC VirtualAlloc(00000000, 00002800, 00001000, 00000004) ret: 02BF0000 [34] [346]
01:30:02:409:497  challen~.exe 02CE016E 0FAC GetModuleFileNameA(00000000, 02BF0000, 00002800) ret: 0000002E [39] [397]
01:30:02:409:556  challen~.exe 02CE022B 0FAC GetStartupInfoA(007EB7A4) ret: 00000000 [29] [291]
01:30:02:409:598  challen~.exe 02CE024A 0FAC GetCommandLineA() ret: 00A47050 [22] [229]
01:30:02:409:754  challen~.exe 02CE0257 0FAC CreateProcessA(02BF0000: "C:\Users\Administrator\Downloads\challenge.exe", 00A47050: "C:\Users\Administrator\Downloads\challenge.exe ", 00000000, 00000000, 00000000, 08000004, 00000000, 00000000, 007EB7A4, 007EB7FC) ret: 00000001 [5111] [51111]
01:30:02:414:923  challen~.exe 02CE0272 0FAC VirtualFree(02BF0000: "C:\Users\Administrator\Downloads\challenge.exe", 00000000, 00008000) ret: 00000001 [103] [1033]
01:30:02:415:051  challen~.exe 02CE0285 0FAC VirtualAlloc(00000000, 00000004, 00001000, 00000004) ret: 02BF0000 [69] [691]
01:30:02:415:150  challen~.exe 02CE02A1 0FAC GetThreadContext(00000180, 02BF0000) ret: 00000001 [620] [6200]
01:30:02:415:800  challen~.exe 02CE02CA 0FAC ReadProcessMemory(0000018C, 003C6008, 007EB7F0, 00000004, 00000000) ret: 00000001 [147] [1474]
01:30:02:416:036  challen~.exe 02CE0306 0FAC VirtualAllocEx(0000018C, 00400000, 00137000, 00003000, 00000040) ret: 00400000 [43] [431]
01:30:02:416:624  challen~.exe 02CE03C1 0FAC WriteProcessMemory(0000018C, 003C6008, 02CE16EC, 00000004, 00000000) ret: 00000001 [46] [467]
01:30:02:416:703  challen~.exe 02CE03E3 0FAC SetThreadContext(00000180, 02BF0000) ret: 00000001 [2736] [27366]
01:30:02:419:468  challen~.exe 02CE03EF 0FAC ResumeThread(00000180) ret: 00000001 [156] [1563]
01:30:02:419:639  challen~.exe 02CE03FB 0FAC CloseHandle(00000180) ret: 00000001 [133] [1334]
01:30:02:419:787  challen~.exe 02CE0407 0FAC CloseHandle(0000018C) ret: 00000001 [23] [239]

Loaded Modules List
00400000 C:\Users\Administrator\Downloads\challenge.exe
77450000 C:\Windows\SYSTEM32\ntdll.dll
766F0000 C:\Windows\System32\KERNEL32.DLL
76190000 C:\Windows\System32\KERNELBASE.dll
76E70000 C:\Windows\System32\USER32.dll
752B0000 C:\Windows\System32\win32u.dll
75280000 C:\Windows\System32\GDI32.dll
75970000 C:\Windows\System32\gdi32full.dll
76670000 C:\Windows\System32\msvcp_win.dll
771F0000 C:\Windows\System32\ucrtbase.dll
76C70000 C:\Windows\System32\IMM32.DLL
10000000 C:\Users\Administrator\Downloads\apilog18pub\intruder.dll
75170000 C:\Windows\system32\uxtheme.dll
75B40000 C:\Windows\System32\msvcrt.dll
763E0000 C:\Windows\System32\combase.dll
76B20000 C:\Windows\System32\RPCRT4.dll
76050000 C:\Windows\System32\MSCTF.dll
77310000 C:\Windows\System32\sechost.dll
76C60000 C:\Windows\System32\psapi.dll


LOG END
```

```
01:30:02:390:804  challen~.exe 02CE07FA 0FAC LoadLibraryA(007EBA54: "kernel32") ret: 766F0000 [19] [198]
01:30:02:390:837  challen~.exe 02CE0831 0FAC GetProcAddress(766F0000, 007EBB4C: "WinExec") ret: 7674F310 [19] [199]
01:30:02:390:872  challen~.exe 02CE089F 0FAC GetProcAddress(766F0000, 007EB8CC: "CreateFileA") ret: 76713980 [19] [192]
01:30:02:390:906  challen~.exe 02CE08DE 0FAC GetProcAddress(766F0000, 007EBB18: "WriteFile") ret: 76713E20 [19] [191]
01:30:02:390:940  challen~.exe 02CE094C 0FAC GetProcAddress(766F0000, 007EB9B8: "CloseHandle") ret: 76713730 [19] [191]
01:30:02:390:978  challen~.exe 02CE09CF 0FAC GetProcAddress(766F0000, 007EB8E8: "CreateProcessA") ret: 76726840 [21] [212]
01:30:02:391:015  challen~.exe 02CE0A60 0FAC GetProcAddress(766F0000, 007EBA74: "GetThreadContext") ret: 76727310 [21] [212]
01:30:02:391:053  challen~.exe 02CE0AD5 0FAC GetProcAddress(766F0000, 007EB9C4: "VirtualAlloc") ret: 76706250 [20] [208]
01:30:02:391:091  challen~.exe 02CE0B58 0FAC GetProcAddress(766F0000, 007EB9A8: "VirtualAllocEx") ret: 76728A80 [26] [263]
01:30:02:391:140  challen~.exe 02CE0BC6 0FAC GetProcAddress(766F0000, 007EB9D4: "VirtualFree") ret: 76706270 [27] [273]
01:30:02:391:191  challen~.exe 02CE0C5E 0FAC GetProcAddress(766F0000, 007EBA60: "ReadProcessMemory") ret: 76727EE0 [27] [276]
01:30:02:391:236  challen~.exe 02CE0CFD 0FAC GetProcAddress(766F0000, 007EB8F8: "WriteProcessMemory") ret: 76728CD0 [21] [216]
01:30:02:391:274  challen~.exe 02CE0D8E 0FAC GetProcAddress(766F0000, 007EB968: "SetThreadContext") ret: 767287B0 [21] [213]
01:30:02:391:312  challen~.exe 02CE0E03 0FAC GetProcAddress(766F0000, 007EB90C: "ResumeThread") ret: 767099D0 [21] [212]
01:30:02:391:350  challen~.exe 02CE0EA9 0FAC GetProcAddress(766F0000, 007EBA14: "WaitForSingleObject") ret: 76713920 [21] [213]
01:30:02:391:388  challen~.exe 02CE0F0C 0FAC GetProcAddress(766F0000, 007EBB24: "GetModuleFileNameA") ret: 76708FF0 [21] [210]
01:30:02:391:426  challen~.exe 02CE0F96 0FAC GetProcAddress(766F0000, 007EB97C: "GetCommandLineA") ret: 76709D50 [20] [207]
```

Open *x32dbg* -> *File* -> *Open* -> *challenge.exe*.

> *View* -> *Modules*
>> *kernel32.dll*
>> *Search symbols* -> Write `VirtualAlloc`
>> *Right click* on *VirtualAlloc* -> *Toggle Breakpoint*

> Go to tab *Breakpoints*, first breakpoint is the *entry point* (`entry breakpoint` is written in summary)
>> *Right click* on *entry breakpoint* -> *Remove*

> *Run*
> Go to tab *Call Stack*
>> First line is `kernel32.VirtualAlloc`, second line don't have module (is written on allocated memory by program not by linker) *double click* on this second line to go on the `EIP` at the last `call` instruction and get the following code

```
009424D6 | FF50 24                  | call dword ptr ds:[eax+24]              | [eax+24]:VirtualAlloc
009424D9 | 8945 F8                  | mov dword ptr ss:[ebp-8],eax            |
009424DC | 8365 F4 00               | and dword ptr ss:[ebp-C],0              |
009424E0 | 6A 00                    | push 0                                  |
009424E2 | 8D45 F4                  | lea eax,dword ptr ss:[ebp-C]            |
009424E5 | 50                       | push eax                                |
009424E6 | FF75 F8                  | push dword ptr ss:[ebp-8]               |
009424E9 | 8B45 08                  | mov eax,dword ptr ss:[ebp+8]            |
009424EC | 8B40 04                  | mov eax,dword ptr ds:[eax+4]            |
009424EF | FF30                     | push dword ptr ds:[eax]                 |
009424F1 | FF75 FC                  | push dword ptr ss:[ebp-4]               |
009424F4 | E8 19000000              | call 942512                             |
009424F9 | 83C4 14                  | add esp,14                              |
009424FC | 8B45 F8                  | mov eax,dword ptr ss:[ebp-8]            |
009424FF | 8945 FC                  | mov dword ptr ss:[ebp-4],eax            |
00942502 | 8B45 08                  | mov eax,dword ptr ss:[ebp+8]            |
00942505 | 8B40 04                  | mov eax,dword ptr ds:[eax+4]            |
00942508 | 8B4D F4                  | mov ecx,dword ptr ss:[ebp-C]            |
0094250B | 8908                     | mov dword ptr ds:[eax],ecx              |
0094250D | FF65 FC                  | jmp dword ptr ss:[ebp-4]                |
00942510 | C9                       | leave                                   |
00942511 | C3                       | ret                                     |
```

You can restart with a breakpoint on `CreateWindowExA`, go to the last EIP value (with the second line in *call stack*), *right click* on the disassembly line -> *Follow in Memory Map* -> *Right click on selected line* -> *Dump Memory to File*.

```
029A0420 | 55                       | push ebp                                |
029A0421 | 8BEC                     | mov ebp,esp                             |
029A0423 | 83EC 70                  | sub esp,70                              |
029A0426 | C645 90 73               | mov byte ptr ss:[ebp-70],73             | 73:'s'
029A042A | C645 91 61               | mov byte ptr ss:[ebp-6F],61             | 61:'a'
029A042E | C645 92 6F               | mov byte ptr ss:[ebp-6E],6F             | 6F:'o'
029A0432 | C645 93 64               | mov byte ptr ss:[ebp-6D],64             | 64:'d'
029A0436 | C645 94 6B               | mov byte ptr ss:[ebp-6C],6B             | 6B:'k'
029A043A | C645 95 66               | mov byte ptr ss:[ebp-6B],66             | 66:'f'
029A043E | C645 96 6E               | mov byte ptr ss:[ebp-6A],6E             | 6E:'n'
029A0442 | C645 97 6F               | mov byte ptr ss:[ebp-69],6F             | 6F:'o'
029A0446 | C645 98 73               | mov byte ptr ss:[ebp-68],73             | 73:'s'
029A044A | C645 99 61               | mov byte ptr ss:[ebp-67],61             | 61:'a'
029A044E | C645 9A 39               | mov byte ptr ss:[ebp-66],39             | 39:'9'
029A0452 | C645 9B 75               | mov byte ptr ss:[ebp-65],75             | 75:'u'
029A0456 | C645 9C 69               | mov byte ptr ss:[ebp-64],69             | 69:'i'
029A045A | C645 9D 6E               | mov byte ptr ss:[ebp-63],6E             | 6E:'n'
029A045E | C645 9E 00               | mov byte ptr ss:[ebp-62],0              |
029A0462 | C645 A4 6D               | mov byte ptr ss:[ebp-5C],6D             | 6D:'m'
029A0466 | C645 A5 66               | mov byte ptr ss:[ebp-5B],66             | 66:'f'
029A046A | C645 A6 6F               | mov byte ptr ss:[ebp-5A],6F             | 6F:'o'
029A046E | C645 A7 61               | mov byte ptr ss:[ebp-59],61             | 61:'a'
029A0472 | C645 A8 73               | mov byte ptr ss:[ebp-58],73             | 73:'s'
029A0476 | C645 A9 6B               | mov byte ptr ss:[ebp-57],6B             | 6B:'k'
029A047A | C645 AA 64               | mov byte ptr ss:[ebp-56],64             | 64:'d'
029A047E | C645 AB 66               | mov byte ptr ss:[ebp-55],66             | 66:'f'
029A0482 | C645 AC 6E               | mov byte ptr ss:[ebp-54],6E             | 6E:'n'
029A0486 | C645 AD 6F               | mov byte ptr ss:[ebp-53],6F             | 6F:'o'
029A048A | C645 AE 61               | mov byte ptr ss:[ebp-52],61             | 61:'a'
029A048E | C645 AF 00               | mov byte ptr ss:[ebp-51],0              |
029A0492 | C745 B0 30000000         | mov dword ptr ss:[ebp-50],30            | 30:'0'
029A0499 | C745 B4 00000000         | mov dword ptr ss:[ebp-4C],0             |
029A04A0 | 8B45 08                  | mov eax,dword ptr ss:[ebp+8]            |
029A04A3 | 8B48 70                  | mov ecx,dword ptr ds:[eax+70]           | ecx:CreateWindowExA, [eax+70]:NtdllDefWindowProc_A
029A04A6 | 894D B8                  | mov dword ptr ss:[ebp-48],ecx           | [ebp-48]:NtdllDefWindowProc_A, ecx:CreateWindowExA
029A04A9 | C745 BC 00000000         | mov dword ptr ss:[ebp-44],0             |
029A04B0 | C745 C0 00000000         | mov dword ptr ss:[ebp-40],0             |
029A04B7 | C745 C4 00000000         | mov dword ptr ss:[ebp-3C],0             |
029A04BE | C745 C8 00000000         | mov dword ptr ss:[ebp-38],0             |
029A04C5 | C745 CC 00000000         | mov dword ptr ss:[ebp-34],0             |
029A04CC | C745 D0 06000000         | mov dword ptr ss:[ebp-30],6             |
029A04D3 | C745 D4 00000000         | mov dword ptr ss:[ebp-2C],0             |
029A04DA | 8D55 90                  | lea edx,dword ptr ss:[ebp-70]           |
029A04DD | 8955 D8                  | mov dword ptr ss:[ebp-28],edx           | [ebp-28]:"saodkfnosa9uin"
029A04E0 | C745 DC 00000000         | mov dword ptr ss:[ebp-24],0             |
029A04E7 | 8D45 B0                  | lea eax,dword ptr ss:[ebp-50]           |
029A04EA | 50                       | push eax                                |
029A04EB | 8B4D 08                  | mov ecx,dword ptr ss:[ebp+8]            | ecx:CreateWindowExA
029A04EE | 8B51 60                  | mov edx,dword ptr ds:[ecx+60]           | edx:"saodkfnosa9uin", ecx+60:CreateWindowExA+60
029A04F1 | FFD2                     | call edx                                |
029A04F3 | 0FB7C0                   | movzx eax,ax                            |
029A04F6 | 85C0                     | test eax,eax                            |
029A04F8 | 75 05                    | jne 29A04FF                             |
029A04FA | E9 AB000000              | jmp 29A05AA                             |
029A04FF | 6A 00                    | push 0                                  |
029A0501 | 6A 00                    | push 0                                  |
029A0503 | 6A 00                    | push 0                                  |
029A0505 | 6A 00                    | push 0                                  |
029A0507 | 68 E8030000              | push 3E8                                |
029A050C | 68 E8030000              | push 3E8                                |
029A0511 | 68 00000080              | push 80000000                           |
029A0516 | 68 00000080              | push 80000000                           |
029A051B | 68 0000CF00              | push CF0000                             |
029A0520 | 8D4D A4                  | lea ecx,dword ptr ss:[ebp-5C]           | ecx:CreateWindowExA
029A0523 | 51                       | push ecx                                | ecx:CreateWindowExA
029A0524 | 8D55 90                  | lea edx,dword ptr ss:[ebp-70]           |
029A0527 | 52                       | push edx                                | edx:"saodkfnosa9uin"
029A0528 | 68 00020000              | push 200                                |
029A052D | 8B45 08                  | mov eax,dword ptr ss:[ebp+8]            |
029A0530 | 8B48 64                  | mov ecx,dword ptr ds:[eax+64]           | ecx:CreateWindowExA, [eax+64]:CreateWindowExA
029A0533 | FFD1                     | call ecx                                | ecx:CreateWindowExA
029A0535 | 8945 A0                  | mov dword ptr ss:[ebp-60],eax           |
029A0538 | 837D A0 00               | cmp dword ptr ss:[ebp-60],0             |
029A053C | 75 02                    | jne 29A0540                             |
029A053E | EB 6A                    | jmp 29A05AA                             |
029A0540 | 68 F4010000              | push 1F4                                |
029A0545 | 6A 64                    | push 64                                 |
029A0547 | 68 00040000              | push 400                                |
029A054C | 8B55 A0                  | mov edx,dword ptr ss:[ebp-60]           |
029A054F | 52                       | push edx                                | edx:"saodkfnosa9uin"
029A0550 | 8B45 08                  | mov eax,dword ptr ss:[ebp+8]            |
029A0553 | 8B48 68                  | mov ecx,dword ptr ds:[eax+68]           | ecx:CreateWindowExA, [eax+68]:PostMessageA
029A0556 | FFD1                     | call ecx                                | ecx:CreateWindowExA
029A0558 | C745 FC 00000000         | mov dword ptr ss:[ebp-4],0              |
029A055F | 837D FC 01               | cmp dword ptr ss:[ebp-4],1              |
029A0563 | 7D 45                    | jge 29A05AA                             |
029A0565 | 6A 00                    | push 0                                  |
029A0567 | 6A 00                    | push 0                                  |
029A0569 | 6A 00                    | push 0                                  |
029A056B | 8D55 E0                  | lea edx,dword ptr ss:[ebp-20]           |
029A056E | 52                       | push edx                                | edx:"saodkfnosa9uin"
029A056F | 8B45 08                  | mov eax,dword ptr ss:[ebp+8]            |
029A0572 | 8B48 6C                  | mov ecx,dword ptr ds:[eax+6C]           | ecx:CreateWindowExA, [eax+6C]:GetMessageA
029A0575 | FFD1                     | call ecx                                | ecx:CreateWindowExA
029A0577 | 85C0                     | test eax,eax                            |
029A0579 | 7E 2F                    | jle 29A05AA                             |
029A057B | 817D E4 00040000         | cmp dword ptr ss:[ebp-1C],400           |
029A0582 | 75 24                    | jne 29A05A8                             |
029A0584 | 837D E8 64               | cmp dword ptr ss:[ebp-18],64            | 64:'d'
029A0588 | 75 1E                    | jne 29A05A8                             |
029A058A | 817D EC F4010000         | cmp dword ptr ss:[ebp-14],1F4           | [ebp-14]:GetFileAttributesA+2B
029A0591 | 75 15                    | jne 29A05A8                             |
029A0593 | 8B55 08                  | mov edx,dword ptr ss:[ebp+8]            |
029A0596 | 52                       | push edx                                | edx:"saodkfnosa9uin"
029A0597 | E8 74FBFFFF              | call 29A0110                            |
029A059C | 83C4 04                  | add esp,4                               |
029A059F | 8B45 FC                  | mov eax,dword ptr ss:[ebp-4]            |
029A05A2 | 83C0 01                  | add eax,1                               |
029A05A5 | 8945 FC                  | mov dword ptr ss:[ebp-4],eax            |
029A05A8 | EB B5                    | jmp 29A055F                             |
029A05AA | 8BE5                     | mov esp,ebp                             |
029A05AC | 5D                       | pop ebp                                 |
029A05AD | C3                       | ret                                     |
029A05AE | CC                       | int3                                    |
029A05AF | CC                       | int3                                    |
029A05B0 | 55                       | push ebp                                |
029A05B1 | 8BEC                     | mov ebp,esp                             |
029A05B3 | 83EC 14                  | sub esp,14                              |
029A05B6 | C645 F0 61               | mov byte ptr ss:[ebp-10],61             | 61:'a'
029A05BA | C645 F1 70               | mov byte ptr ss:[ebp-F],70              | 70:'p'
029A05BE | C645 F2 66               | mov byte ptr ss:[ebp-E],66              | 66:'f'
029A05C2 | C645 F3 48               | mov byte ptr ss:[ebp-D],48              | 48:'H'
029A05C6 | C645 F4 51               | mov byte ptr ss:[ebp-C],51              | 51:'Q'
029A05CA | C645 F5 00               | mov byte ptr ss:[ebp-B],0               |
029A05CE | C745 F8 00000000         | mov dword ptr ss:[ebp-8],0              |
029A05D5 | C745 FC 00000000         | mov dword ptr ss:[ebp-4],0              |
029A05DC | 837D FC 6F               | cmp dword ptr ss:[ebp-4],6F             | 6F:'o'
029A05E0 | 74 3C                    | je 29A061E                              |
029A05E2 | 8D45 F0                  | lea eax,dword ptr ss:[ebp-10]           |
029A05E5 | 50                       | push eax                                |
029A05E6 | 8B4D 08                  | mov ecx,dword ptr ss:[ebp+8]            | ecx:CreateWindowExA
029A05E9 | 8B51 74                  | mov edx,dword ptr ds:[ecx+74]           | edx:"saodkfnosa9uin", ecx+74:CreateWindowExA+74
029A05EC | FFD2                     | call edx                                |
029A05EE | 8945 EC                  | mov dword ptr ss:[ebp-14],eax           | [ebp-14]:GetFileAttributesA+2B
029A05F1 | 837D F8 01               | cmp dword ptr ss:[ebp-8],1              |
029A05F5 | 76 1C                    | jbe 29A0613                             |
029A05F7 | 817D EC DF7A6300         | cmp dword ptr ss:[ebp-14],637ADF        | [ebp-14]:GetFileAttributesA+2B
029A05FE | 74 13                    | je 29A0613                              |
029A0600 | C745 FC 6F000000         | mov dword ptr ss:[ebp-4],6F             | 6F:'o'
029A0607 | 8B45 08                  | mov eax,dword ptr ss:[ebp+8]            |
029A060A | 50                       | push eax                                |
029A060B | E8 10FEFFFF              | call 29A0420                            |
029A0610 | 83C4 04                  | add esp,4                               |
029A0613 | 8B4D F8                  | mov ecx,dword ptr ss:[ebp-8]            | ecx:CreateWindowExA
029A0616 | 83C1 01                  | add ecx,1                               | ecx:CreateWindowExA
029A0619 | 894D F8                  | mov dword ptr ss:[ebp-8],ecx            | ecx:CreateWindowExA
029A061C | EB BE                    | jmp 29A05DC                             |
029A061E | 8BE5                     | mov esp,ebp                             |
029A0620 | 5D                       | pop ebp                                 |
029A0621 | C3                       | ret                                     |
```