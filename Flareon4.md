# Flareon 4

```
┌──(kali㉿kali)-[~]
└─$ python
Python 3.11.9 (main, Apr 10 2024, 13:16:36) [GCC 13.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> from codecs import *
>>> decode("PyvragFvqrYbtvafNerRnfl@syner-ba.pbz", "rot13")
'ClientSideLoginsAreEasy@flare-on.com'
>>> exit()

┌──(kali㉿kali)-[~/Downloads/FLAREOn_2017]
└─$ ProgramExecutableAnalyzer.py 02/IgniteMe.exe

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
Address PE magic bytes    0000003c-00000040    c0000000                                 ....                 PE offset: 192

************************************************************** Rich Headers ***************************************************************

Checksum                  00000174-00000178    51a2cc92                                 Q...                 2462884433
Calcul checksum           00000174-00000178    92cca251                                 ...Q                 Valid checksum
Rich header               00000140-00000174    01045bd2                                 ..[.                 [ C ] VS2015 UPD1 build 23506
Rich header               00000140-00000174    01025bd2                                 ..[.                 [LNK] VS2015 UPD1 build 23506
Rich header               00000140-00000174    00010000                                 ....                 [---] Unmarked objects

*************************************************************** NT Headers ****************************************************************

PE magic bytes            000000c0-000000c4    50450000                                 PE..                 Program Executable magic (PE)

************************************************************** File Headers ***************************************************************

Machine                   000000c4-000000c6    4c01                                     L.                   Intel I386/I486/I586
Number of sections        000000c6-000000c8    0300                                     ..                   3 sections
DateTimeStamp             000000c8-000000cc    b73f5d59                                 .?]Y                 Wed Jul  5 21:36:23 2017
Size Optional Header      000000d4-000000d6    e000                                     ..                   Optional headers size: 224
Characteristics           000000d6-000000d8    0301                                     ..                   Image only - No relocations
Characteristics           000000d6-000000d8    0301                                     ..                   Image only - can be run
Characteristics           000000d6-000000d8    0301                                     ..                   32 bit word architecture
Characteristics           000000d6-000000d8    0301                                     ..                   No debug informations


************************************************************ Optional Headers *************************************************************

Magic                     000000d8-000000da    0b01                                     ..                   PE32 magic
MajorVersion              000000da-000000db    0e                                       .                    Major linker version: 14
MinorVersion              000000db-000000dc    00                                       .                    Minor linker version: 0
SizeOfCode                000000dc-000000e0    00040000                                 ....                 .text section size: 1024
SizeInitData              000000e0-000000e4    00060000                                 ....                 .data section size: 1536
SizeUnInitData            000000e4-000000e8    00000000                                 ....                 .bss section size: 0
AddressEntryPoint         000000e8-000000ec    b0110000                                 ....                 _start position: 4528
BaseOfCode                000000ec-000000f0    00100000                                 ....                 .text position: 4096
BaseOfData                000000f0-000000f4    00200000                                 . ..                 .data position: 8192
ImageBase                 000000f4-000000f8    00004000                                 ..@.                 Loaded position: (4194304)
SectionAlignment          000000f8-000000fc    00100000                                 ....                 Section alignment: 4096
FileAlignment             000000fc-00000100    00020000                                 ....                 File alignment: 512
MajorOsVersion            00000100-00000102    0500                                     ..                   Major OS version: 5
MinorOsVersion            00000102-00000104    0100                                     ..                   Minor OS version: 1
MajorImageVersion         00000104-00000106    0000                                     ..                   Maj Image version: 0
MinorImageVersion         00000106-00000108    0000                                     ..                   Min Image version: 0
MajorSubsystemVersion     00000108-0000010a    0500                                     ..                   Maj SubSystem version: 5
MinorSubsystemVersion     0000010a-0000010c    0100                                     ..                   Min SubSystem version: 1
Win32VersionValue         0000010c-00000110    00000000                                 ....                 Win32 version: 0
SizeOfImage               00000110-00000114    00400000                                 .@..                 Image (memory) size: 16384
SizeOfHeaders             00000114-00000118    00040000                                 ....                 Headers size: 1024
CheckSum                  00000118-0000011c    00000000                                 ....                 Checksum: 0
Subsystem                 0000011c-0000011e    0300                                     ..                   Windows console subsystem
DllCharacteristics        0000011e-00000120    0004                                     ..                   No structured exception
SizeOfStackReserve        00000120-00000124    00001000                                 ....                 1048576 bytes reserved (stack)
SizeOfStackCommit         00000124-00000128    00100000                                 ....                 Stack commit size: 4096
SizeOfHeapReserve         00000128-0000012c    00001000                                 ....                 1048576 bytes reserved (heap)
SizeOfHeapCommit          00000130-00000134    00100000                                 ....                 Heap commit size: 4096

************************************************************ Data Directories *************************************************************

ExportSymbolsTable        00000138-00000140    0000000000000000                         ........             Size: 0 ; RVA: 0
ImportSymbolsTable        00000140-00000148    0021000028000000                         .!..(...             Size: 40 ; RVA: 8448
ResourceTable             00000148-00000150    0000000000000000                         ........             Size: 0 ; RVA: 0
ExceptionTable            00000150-00000158    0000000000000000                         ........             Size: 0 ; RVA: 0
CertificateTable          00000158-00000160    0000000000000000                         ........             Size: 0 ; RVA: 0
BaseRelocationTable       00000160-00000168    0000000000000000                         ........             Size: 0 ; RVA: 0
DebuggingInformation      00000168-00000170    0000000000000000                         ........             Size: 0 ; RVA: 0
ArchitectureData          00000170-00000178    0000000000000000                         ........             Size: 0 ; RVA: 0
GlobalPointerRegister     00000178-00000180    0000000000000000                         ........             Size: 0 ; RVA: 0
ThreadStorageTable        00000180-00000188    0000000000000000                         ........             Size: 0 ; RVA: 0
LoadConfigurationTable    00000188-00000190    0000000000000000                         ........             Size: 0 ; RVA: 0
BoundImportTable          00000190-00000198    0000000000000000                         ........             Size: 0 ; RVA: 0
ImportAddressTable        00000198-000001a0    0020000014000000                         . ......             Size: 20 ; RVA: 8192
DelayImportDescriptor     000001a0-000001a8    0000000000000000                         ........             Size: 0 ; RVA: 0
CLR_Header                000001a8-000001b0    0000000000000000                         ........             Size: 0 ; RVA: 0
Reserved                  000001b0-000001b8    0000000000000000                         ........             Size: 0 ; RVA: 0

**************************************************************** Sections *****************************************************************

Section .text             000001c0-000001c4    3e020000                                 >...                 Physical address: 574
Section .text             000001c4-000001c8    00100000                                 ....                 Virtual address: 4096
Section .text             000001c8-000001cc    00040000                                 ....                 Size of data: 1024
Section .text             000001cc-000001d0    00040000                                 ....                 Data address: 1024
Section .text             000001dc-000001e0    20000060                                  ..`                 Executable code
Section .text             000001dc-000001e0    20000060                                  ..`                 Executed as code
Section .text             000001dc-000001e0    20000060                                  ..`                 Read permissions
Entry point section       000001dc-000001e0    20000060                                  ..`                 .text
Section .rdata            000001e8-000001ec    80010000                                 ....                 Physical address: 384
Section .rdata            000001ec-000001f0    00200000                                 . ..                 Virtual address: 8192
Section .rdata            000001f0-000001f4    00020000                                 ....                 Size of data: 512
Section .rdata            000001f4-000001f8    00080000                                 ....                 Data address: 2048
Section .rdata            00000204-00000208    40000040                                 @..@                 Initialized data
Section .rdata            00000204-00000208    40000040                                 @..@                 Read permissions
Section .data             00000210-00000214    84020000                                 ....                 Physical address: 644
Section .data             00000214-00000218    00300000                                 .0..                 Virtual address: 12288
Section .data             00000218-0000021c    00020000                                 ....                 Size of data: 512
Section .data             0000021c-00000220    000a0000                                 ....                 Data address: 2560
Section .data             0000022c-00000230    400000c0                                 @...                 Initialized data
Section .data             0000022c-00000230    400000c0                                 @...                 Read permissions
Section .data             0000022c-00000230    400000c0                                 @...                 Write permissions

*********************************************************** Functions imported ************************************************************

DateTimeStamp             00000904-00000908    00000000                                 ....                 Thu Jan  1 01:00:00 1970
Name                      00000972-0000097e    4b45524e454c33322e646c6c                 KERNEL32.dll
Function name             0000094e-00000957    5265616446696c65                         ReadFile
Function name             0000095a-00000964    577269746546696c65                       WriteFile
Function name             00000966-00000972    4578697450726f63657373                   ExitProcess
Function name             0000093e-0000094b    47657453746448616e646c65                 GetStdHandle
DateTimeStamp             00000918-0000091c    00000000                                 ....                 Thu Jan  1 01:00:00 1970

┌──(kali㉿kali)-[~/Downloads/FLAREOn_2017]
└─$ strings -9 02/IgniteMe.exe
!This program cannot be run in DOS mode.
GetStdHandle
WriteFile
ExitProcess
KERNEL32.dll
+DonV   _EGs&
G1v3 m3 t3h fl4g:
G00d j0b!
N0t t00 h0t R we? 7ry 4ga1nz plzzz!

┌──(kali㉿kali)-[~/Downloads/FLAREOn_2017]
└─$ r2 -a 'x86' -b 32 02/IgniteMe.exe
WARN: Relocs has not been applied. Please use `-e bin.relocs.apply=true` or `-e bin.cache=true` next time
[0x004011b0]> aaaa
INFO: Analyze all flags starting with sym. and entry0 (aa)
INFO: Analyze imports (af@@@i)
INFO: Analyze entrypoint (af@ entry0)
INFO: Analyze symbols (af@@@s)
INFO: Analyze all functions arguments/locals (afva@@@F)
INFO: Analyze function calls (aac)
INFO: Analyze len bytes of instructions for references (aar)
INFO: Finding and parsing C++ vtables (avrr)
INFO: Analyzing methods (af @@ method.*)
INFO: Recovering local variables (afva@@@F)
INFO: Type matching analysis for all functions (aaft)
INFO: Propagate noreturn information (aanr)
INFO: Scanning for strings constructed in code (/azs)
INFO: Finding function preludes (aap)
INFO: Enable anal.types.constraint for experimental type propagation
[0x004011b0]> agC
                                                                                   ┌────────────────────┐
                                                                                   │  entry0            │
                                                                                   └────────────────────┘
                                                                                         v
                                                                                         │
      ┌──────────────────────────────────────────────────────────────────────────────────│
      │                                         ┌────────────────────────────────────────│
      │                                         │                                        │────┐
      │                                         │                                        │─────────────────────────────────┐
      │                                         │                                        └───────────────────────────────────────────────────────────┐
      │                                         │                                             │                            │                         │
┌─────────────────────────────────────┐   ┌──────────────────────────────────┐          ┌────────────────────┐       ┌────────────────────┐    ┌────────────────────────────────────┐
│  sym.imp.KERNEL32.dll_GetStdHandle  │   │  sym.imp.KERNEL32.dll_WriteFile  │          │  fcn.004010f0      │       │  fcn.00401050      │    │  sym.imp.KERNEL32.dll_ExitProcess  │
└─────────────────────────────────────┘   └──────────────────────────────────┘          └────────────────────┘       └────────────────────┘    └────────────────────────────────────┘
                                                                                              t                            t
                                                                                              │                            │
                                                                        ┌─────────────────────│                            │
                                                                        │                     └───────────────┐            │
                                                                        │                                     ┌────────────│
                                                                        │                                     │            └────────────┐
                                                                        │                                     │                         │
                                                                  ┌─────────────────────────────────┐   ┌────────────────────┐    ┌────────────────────┐
                                                                  │  sym.imp.KERNEL32.dll_ReadFile  │   │  fcn.00401020      │    │  fcn.00401000      │
                                                                  └─────────────────────────────────┘   └────────────────────┘    └────────────────────┘
[0x004011b0]> pdf
            ;-- eip:
┌ 138: entry0 ();
│           ; var int32_t var_4h @ ebp-0x4
│           0x004011b0      55             push ebp
│           0x004011b1      8bec           mov ebp, esp
│           0x004011b3      51             push ecx
│           0x004011b4      c745fc0000..   mov dword [var_4h], 0
│           0x004011bb      6af6           push 0xfffffffffffffff6     ; DWORD nStdHandle
│           0x004011bd      ff150c204000   call dword [sym.imp.KERNEL32.dll_GetStdHandle] ; 0x40200c ; "<!" ; HANDLE GetStdHandle(DWORD nStdHandle)
│           0x004011c3      a370304000     mov dword [0x403070], eax   ; [0x403070:4]=0
│           0x004011c8      6af5           push 0xfffffffffffffff5     ; DWORD nStdHandle
│           0x004011ca      ff150c204000   call dword [sym.imp.KERNEL32.dll_GetStdHandle] ; 0x40200c ; "<!" ; HANDLE GetStdHandle(DWORD nStdHandle)
│           0x004011d0      a374304000     mov dword [0x403074], eax   ; [0x403074:4]=0
│           0x004011d5      6a00           push 0
│           0x004011d7      8d45fc         lea eax, [var_4h]
│           0x004011da      50             push eax
│           0x004011db      6a13           push 0x13                   ; 19
│           0x004011dd      6828304000     push str.G1v3_m3_t3h_fl4g:  ; 0x403028 ; "G1v3 m3 t3h fl4g: "
│           0x004011e2      8b0d74304000   mov ecx, dword [0x403074]   ; [0x403074:4]=0
│           0x004011e8      51             push ecx                    ; HANDLE hFile
│           0x004011e9      ff1504204000   call dword [sym.imp.KERNEL32.dll_WriteFile] ; 0x402004 ; "X!" ; BOOL WriteFile(HANDLE hFile, LPCVOID lpBuffer, DWORD nNumberOfBytesToWrite, LPDWORD lpNumberOfBytesWritten, LPOVERLAPPED lpOverlapped)
│           0x004011ef      e8fcfeffff     call fcn.004010f0
│           0x004011f4      e857feffff     call fcn.00401050
│           0x004011f9      85c0           test eax, eax
│       ┌─< 0x004011fb      741b           je 0x401218
│       │   0x004011fd      6a00           push 0
│       │   0x004011ff      8d55fc         lea edx, [var_4h]
│       │   0x00401202      52             push edx
│       │   0x00401203      6a0a           push 0xa                    ; 10
│       │   0x00401205      683c304000     push str.G00d_j0b_          ; 0x40303c ; "G00d j0b!"
│       │   0x0040120a      a174304000     mov eax, dword [0x403074]   ; [0x403074:4]=0
│       │   0x0040120f      50             push eax                    ; HANDLE hFile
│       │   0x00401210      ff1504204000   call dword [sym.imp.KERNEL32.dll_WriteFile] ; 0x402004 ; "X!" ; BOOL WriteFile(HANDLE hFile, LPCVOID lpBuffer, DWORD nNumberOfBytesToWrite, LPDWORD lpNumberOfBytesWritten, LPOVERLAPPED lpOverlapped)
│      ┌──< 0x00401216      eb1a           jmp 0x401232
│      ││   ; CODE XREF from entry0 @ 0x4011fb(x)
│      │└─> 0x00401218      6a00           push 0
│      │    0x0040121a      8d4dfc         lea ecx, [var_4h]
│      │    0x0040121d      51             push ecx
│      │    0x0040121e      6a24           push 0x24                   ; '$' ; 36
│      │    0x00401220      6848304000     push str.N0t_t00_h0t_R_we__7ry_4ga1nz_plzzz_ ; 0x403048 ; "N0t t00 h0t R we? 7ry 4ga1nz plzzz!"
│      │    0x00401225      8b1574304000   mov edx, dword [0x403074]   ; [0x403074:4]=0
│      │    0x0040122b      52             push edx                    ; HANDLE hFile
│      │    0x0040122c      ff1504204000   call dword [sym.imp.KERNEL32.dll_WriteFile] ; 0x402004 ; "X!" ; BOOL WriteFile(HANDLE hFile, LPCVOID lpBuffer, DWORD nNumberOfBytesToWrite, LPDWORD lpNumberOfBytesWritten, LPOVERLAPPED lpOverlapped)
│      │    ; CODE XREF from entry0 @ 0x401216(x)
│      └──> 0x00401232      6a00           push 0
└           0x00401234      ff1508204000   call dword [sym.imp.KERNEL32.dll_ExitProcess] ; 0x402008 ; "d!" ; VOID ExitProcess(UINT uExitCode)
[0x004011b0]> s fcn.004010f0
[0x004010f0]> pdf
            ; CALL XREF from entry0 @ 0x4011ef(x)
┌ 191: fcn.004010f0 ();
│           ; var LPVOID *var_1h @ ebp-0x1
│           ; var uint32_t var_8h @ ebp-0x8
│           ; var LPDWORD *lpNumberOfBytesRead @ ebp-0xc
│           ; var LPVOID *lpBuffer @ ebp-0x110
│           0x004010f0      55             push ebp
│           0x004010f1      8bec           mov ebp, esp
│           0x004010f3      81ec10010000   sub esp, 0x110
│           0x004010f9      c645ff00       mov byte [var_1h], 0
│           0x004010fd      c745f80000..   mov dword [var_8h], 0
│           0x00401104      c745f80000..   mov dword [var_8h], 0
│       ┌─< 0x0040110b      eb09           jmp 0x401116
│       │   ; CODE XREF from fcn.004010f0 @ 0x40112a(x)
│      ┌──> 0x0040110d      8b45f8         mov eax, dword [var_8h]
│      ╎│   0x00401110      83c001         add eax, 1
│      ╎│   0x00401113      8945f8         mov dword [var_8h], eax
│      ╎│   ; CODE XREF from fcn.004010f0 @ 0x40110b(x)
│      ╎└─> 0x00401116      817df80401..   cmp dword [var_8h], 0x104
│      ╎┌─< 0x0040111d      730d           jae 0x40112c
│      ╎│   0x0040111f      8b4df8         mov ecx, dword [var_8h]
│      ╎│   0x00401122      c6840df0fe..   mov byte [ebp + ecx - 0x110], 0
│      └──< 0x0040112a      ebe1           jmp 0x40110d
│       │   ; CODE XREF from fcn.004010f0 @ 0x40111d(x)
│       └─> 0x0040112c      6a00           push 0
│           0x0040112e      8d55f4         lea edx, [lpNumberOfBytesRead]
│           0x00401131      52             push edx                    ; LPDWORD lpNumberOfBytesRead
│           0x00401132      6804010000     push 0x104                  ; 260 ; DWORD nNumberOfBytesToRead
│           0x00401137      8d85f0feffff   lea eax, [lpBuffer]
│           0x0040113d      50             push eax                    ; LPVOID lpBuffer
│           0x0040113e      8b0d70304000   mov ecx, dword [0x403070]   ; [0x403070:4]=0
│           0x00401144      51             push ecx                    ; HANDLE hFile
│           0x00401145      ff1500204000   call dword [sym.imp.KERNEL32.dll_ReadFile] ; 0x402000 ; "L!" ; BOOL ReadFile(HANDLE hFile, LPVOID lpBuffer, DWORD nNumberOfBytesToRead, LPDWORD lpNumberOfBytesRead, LPOVERLAPPED lpOverlapped)
│           0x0040114b      c745f80000..   mov dword [var_8h], 0
│       ┌─< 0x00401152      eb09           jmp 0x40115d
│       │   ; CODE XREF from fcn.004010f0 @ 0x4011a4(x)
│      ┌──> 0x00401154      8b55f8         mov edx, dword [var_8h]
│      ╎│   0x00401157      83c201         add edx, 1
│      ╎│   0x0040115a      8955f8         mov dword [var_8h], edx
│      ╎│   ; CODE XREF from fcn.004010f0 @ 0x401152(x)
│      ╎└─> 0x0040115d      8d85f0feffff   lea eax, [lpBuffer]
│      ╎    0x00401163      50             push eax
│      ╎    0x00401164      e8b7feffff     call fcn.00401020
│      ╎    0x00401169      83c404         add esp, 4
│      ╎    0x0040116c      3945f8         cmp dword [var_8h], eax
│      ╎┌─< 0x0040116f      7335           jae 0x4011a6
│      ╎│   0x00401171      8b4df8         mov ecx, dword [var_8h]
│      ╎│   0x00401174      8a940df0fe..   mov dl, byte [ebp + ecx - 0x110]
│      ╎│   0x0040117b      8855ff         mov byte [var_1h], dl
│      ╎│   0x0040117e      0fb645ff       movzx eax, byte [var_1h]
│      ╎│   0x00401182      83f80a         cmp eax, 0xa                ; 10
│     ┌───< 0x00401185      741d           je 0x4011a4
│     │╎│   0x00401187      0fb64dff       movzx ecx, byte [var_1h]
│     │╎│   0x0040118b      83f90d         cmp ecx, 0xd                ; 13
│    ┌────< 0x0040118e      7414           je 0x4011a4
│    ││╎│   0x00401190      0fb655ff       movzx edx, byte [var_1h]
│    ││╎│   0x00401194      85d2           test edx, edx
│   ┌─────< 0x00401196      740c           je 0x4011a4
│   │││╎│   0x00401198      8b45f8         mov eax, dword [var_8h]
│   │││╎│   0x0040119b      8a4dff         mov cl, byte [var_1h]
│   │││╎│   0x0040119e      888878304000   mov byte [eax + 0x403078], cl ; [0x403078:1]=0
│   │││││   ; CODE XREFS from fcn.004010f0 @ 0x401185(x), 0x40118e(x), 0x401196(x)
│   └└└└──< 0x004011a4      ebae           jmp 0x401154
│       │   ; CODE XREF from fcn.004010f0 @ 0x40116f(x)
│       └─> 0x004011a6      b801000000     mov eax, 1
│           0x004011ab      8be5           mov esp, ebp
│           0x004011ad      5d             pop ebp
└           0x004011ae      c3             ret
[0x004010f0]> s fcn.00401050
[0x00401050]> pdf
            ; CALL XREF from entry0 @ 0x4011f4(x)
┌ 158: fcn.00401050 ();
│           ; var int32_t var_1h @ ebp-0x1
│           ; var signed int var_8h @ ebp-0x8
│           ; var int32_t var_ch @ ebp-0xc
│           0x00401050      55             push ebp
│           0x00401051      8bec           mov ebp, esp
│           0x00401053      83ec0c         sub esp, 0xc
│           0x00401056      6878304000     push 0x403078               ; 'x0@'
│           0x0040105b      e8c0ffffff     call fcn.00401020
│           0x00401060      83c404         add esp, 4
│           0x00401063      8945f4         mov dword [var_ch], eax
│           0x00401066      e895ffffff     call fcn.00401000
│           0x0040106b      8845ff         mov byte [var_1h], al
│           0x0040106e      8b45f4         mov eax, dword [var_ch]
│           0x00401071      83e801         sub eax, 1
│           0x00401074      8945f8         mov dword [var_8h], eax
│       ┌─< 0x00401077      eb09           jmp 0x401082
│       │   ; CODE XREF from fcn.00401050 @ 0x4010ad(x)
│      ┌──> 0x00401079      8b4df8         mov ecx, dword [var_8h]
│      ╎│   0x0040107c      83e901         sub ecx, 1
│      ╎│   0x0040107f      894df8         mov dword [var_8h], ecx
│      ╎│   ; CODE XREF from fcn.00401050 @ 0x401077(x)
│      ╎└─> 0x00401082      837df800       cmp dword [var_8h], 0
│      ╎┌─< 0x00401086      7c27           jl 0x4010af
│      ╎│   0x00401088      8b55f8         mov edx, dword [var_8h]
│      ╎│   0x0040108b      0fbe827830..   movsx eax, byte [edx + 0x403078]
│      ╎│   0x00401092      0fb64dff       movzx ecx, byte [var_1h]
│      ╎│   0x00401096      33c1           xor eax, ecx
│      ╎│   0x00401098      8b55f8         mov edx, dword [var_8h]
│      ╎│   0x0040109b      888280314000   mov byte [edx + 0x403180], al ; [0x403180:1]=0
│      ╎│   0x004010a1      8b45f8         mov eax, dword [var_8h]
│      ╎│   0x004010a4      8a8878304000   mov cl, byte [eax + 0x403078]
│      ╎│   0x004010aa      884dff         mov byte [var_1h], cl
│      └──< 0x004010ad      ebca           jmp 0x401079
│       │   ; CODE XREF from fcn.00401050 @ 0x401086(x)
│       └─> 0x004010af      c745f80000..   mov dword [var_8h], 0
│       ┌─< 0x004010b6      eb09           jmp 0x4010c1
│       │   ; CODE XREF from fcn.00401050 @ 0x4010e3(x)
│      ┌──> 0x004010b8      8b55f8         mov edx, dword [var_8h]
│      ╎│   0x004010bb      83c201         add edx, 1
│      ╎│   0x004010be      8955f8         mov dword [var_8h], edx
│      ╎│   ; CODE XREF from fcn.00401050 @ 0x4010b6(x)
│      ╎└─> 0x004010c1      837df827       cmp dword [var_8h], 0x27    ; '\''
│      ╎┌─< 0x004010c5      731e           jae 0x4010e5
│      ╎│   0x004010c7      8b45f8         mov eax, dword [var_8h]
│      ╎│   0x004010ca      0fbe888031..   movsx ecx, byte [eax + 0x403180]
│      ╎│   0x004010d1      8b55f8         mov edx, dword [var_8h]
│      ╎│   0x004010d4      0fb6820030..   movzx eax, byte [edx + str._rIE] ; [0x403000:1]=13 ; "\r&IE*\x17xD+l]^E\x12/\x17+DonV\t_EGs&\n\r\x13\x17HB\x01@M\f\x02i"
│      ╎│   0x004010db      3bc8           cmp ecx, eax
│     ┌───< 0x004010dd      7404           je 0x4010e3
│     │╎│   0x004010df      33c0           xor eax, eax
│    ┌────< 0x004010e1      eb07           jmp 0x4010ea
│    ││││   ; CODE XREF from fcn.00401050 @ 0x4010dd(x)
│    │└└──< 0x004010e3      ebd3           jmp 0x4010b8
│    │  │   ; CODE XREF from fcn.00401050 @ 0x4010c5(x)
│    │  └─> 0x004010e5      b801000000     mov eax, 1
│    │      ; CODE XREF from fcn.00401050 @ 0x4010e1(x)
│    └────> 0x004010ea      8be5           mov esp, ebp
│           0x004010ec      5d             pop ebp
└           0x004010ed      c3             ret
[0x00401050]>  # fcn.00401050 ();          push eax

                                                            ┌─────────────────────────────────────────┐
                                                            │  0x401050                               │
                                                            │   ; CALL XREF from entry0 @ 0x4011f4(x) │
                                                            │ 158: fcn.00401050 ();                   │
                                                            │ ; var int32_t var_1h @ ebp-0x1          │
                                                            │ ; var signed int var_8h @ ebp-0x8       │
                                                            │ ; var int32_t var_ch @ ebp-0xc          │
                                                            │ push ebp                                │
                                                            │ mov ebp, esp                            │
                                                            │ sub esp, 0xc                            │
                                                            │ ; 'x0@'                                 │
                                                            │ push 0x403078                           │
                                                            │ call fcn.00401020;[oa]                  │
                                                            │ add esp, 4                              │
                                                            │ mov dword [var_ch], eax                 │
                                                            │ call fcn.00401000;[ob]                  │
                                                            │ mov byte [var_1h], al                   │
                                                            │ mov eax, dword [var_ch]                 │
                                                            │ sub eax, 1                              │
                                                            │ mov dword [var_8h], eax                 │
                                                            │ jmp 0x401082                            │
                                                            └─────────────────────────────────────────┘
                                                                v
                                                                │
                                                                │
                                ┌─────────────────────────────────┐
                                │                               │ │
                                │                         ┌─────────────────────────────────────────────┐
                                │                         │  0x401082                                   │
                                │                         │ ; CODE XREF from fcn.00401050 @ 0x401077(x) │
                                │                         │ cmp dword [var_8h], 0                       │
                                │                         │ jl 0x4010af                                 │
                                │                         └─────────────────────────────────────────────┘
                                │                                 f t
                                │                                 │ │
                                │                                 │ └──────────────────┐
                                │        ┌────────────────────────┘                    │
                                │        │                                             │
                                │    ┌─────────────────────────────────────┐       ┌─────────────────────────────────────────────┐
                                │    │  0x401088                           │       │  0x4010af                                   │
                                │    │ mov edx, dword [var_8h]             │       │ ; CODE XREF from fcn.00401050 @ 0x401086(x) │
                                │    │ movsx eax, byte [edx + 0x403078]    │       │ mov dword [var_8h], 0                       │
                                │    │ movzx ecx, byte [var_1h]            │       │ jmp 0x4010c1                                │
                                │    │ xor eax, ecx                        │       └─────────────────────────────────────────────┘
                                │    │ mov edx, dword [var_8h]             │           v
                                │    │ ; [0x403180:1]=0                    │           │
                                │    │ mov byte [edx + 0x403180], al       │           │
                                │    │ mov eax, dword [var_8h]             │           │
                                │    │ mov cl, byte [eax + 0x403078]       │           │
                                │    │ mov byte [var_1h], cl               │           │
                                │    │ jmp 0x401079                        │           │
                                │    └─────────────────────────────────────┘           │
                                │        v                                             │
                                │        │                                             │
                                │    ┌───┘                                             │
                                │    │                                                 └─┐ ┌───────────────────────────────────────┐
                                │    │                                                   │ │                                       │
                                │┌─────────────────────────────────────────────┐   ┌─────────────────────────────────────────────┐ │
                                ││  0x401079                                   │   │  0x4010c1                                   │ │
                                ││ ; CODE XREF from fcn.00401050 @ 0x4010ad(x) │   │ ; CODE XREF from fcn.00401050 @ 0x4010b6(x) │ │
                                ││ mov ecx, dword [var_8h]                     │   │ ; '\''                                      │ │
                                ││ sub ecx, 1                                  │   │ cmp dword [var_8h], 0x27                    │ │
                                ││ mov dword [var_8h], ecx                     │   │ jae 0x4010e5                                │ │
                                │└─────────────────────────────────────────────┘   └─────────────────────────────────────────────┘ │
                                │    v                                                   t f                                       │
                                │    │                                                   │ │                                       │
                                └────┘                                                   │ │                                       │
                                                                                ┌────────┘ │                                       │
    ┌──────────────────────────────────────────────────────────────────────────────────────┘                                       │
    │                                                                           │                                                  │
┌───────────────────────────────────────────────────────────────────────┐   ┌─────────────────────────────────────────────┐        │
│  0x4010c7                                                             │   │  0x4010e5                                   │        │
│ mov eax, dword [var_8h]                                               │   │ ; CODE XREF from fcn.00401050 @ 0x4010c5(x) │        │
│ movsx ecx, byte [eax + 0x403180]                                      │   │ mov eax, 1                                  │        │
│ mov edx, dword [var_8h]                                               │   └─────────────────────────────────────────────┘        │
│ ; [0x403000:1]=13                                                     │       v                                                  │
│ ; "\r&IE*\x17xD+l]^E\x12/\x17+DonV\t_EGs&\n\r\x13\x17HB\x01@M\f\x02i" │       │                                                  │
│ movzx eax, byte [edx + str._rIE]                                      │       │                                                  │
│ cmp ecx, eax                                                          │       │                                                  │
│ je 0x4010e3                                                           │       │                                                  │
└───────────────────────────────────────────────────────────────────────┘       │                                                  │
        f t                                                                     │                                                  │
        │ │                                                                     │                                                  │
        │ └─────────────────────────────────────────────────────────────────────│                                                  │
        └────────────────────┐                                                  │                                                  │
                             │                                          ┌───────┘                                                  │
                             │                                          │       │                                                  │
                         ┌────────────────────┐                         │   ┌─────────────────────────────────────────────┐        │
                         │  0x4010df          │                         │   │  0x4010e3                                   │        │
                         │ xor eax, eax       │                         │   │ ; CODE XREF from fcn.00401050 @ 0x4010dd(x) │        │
                         │ jmp 0x4010ea       │                         │   │ jmp 0x4010b8                                │        │
                         └────────────────────┘                         │   └─────────────────────────────────────────────┘        │
                             v                                          │       v                                                  │
                             │                                          │       │                                                  │
                             └───────┐                                  │       │                                                  │
                                     │                                  │       └────┐                                             │
                                     │ ┌────────────────────────────────┘            │                                             │
                                     │ │                                             │                                             │
                               ┌─────────────────────────────────────────────┐   ┌─────────────────────────────────────────────┐   │
                               │  0x4010ea                                   │   │  0x4010b8                                   │   │
                               │ ; CODE XREF from fcn.00401050 @ 0x4010e1(x) │   │ ; CODE XREF from fcn.00401050 @ 0x4010e3(x) │   │
                               │ mov esp, ebp                                │   │ mov edx, dword [var_8h]                     │   │
                               │ pop ebp                                     │   │ add edx, 1                                  │   │
                               │ ret                                         │   │ mov dword [var_8h], edx                     │   │
                               └─────────────────────────────────────────────┘   └─────────────────────────────────────────────┘   │
                                                                                     v                                             │
                                                                                     │                                             │
                                                                                     └─────────────────────────────────────────────┘
[0x00401050]>
[0x00401050]> s fcn.00401020
[0x00401020]> pdf
            ; CALL XREF from fcn.00401050 @ 0x40105b(x)
            ; CALL XREF from fcn.004010f0 @ 0x401164(x)
┌ 42: fcn.00401020 (LPVOID *arg_8h);
│           ; arg LPVOID *arg_8h @ ebp+0x8
│           ; var int32_t var_4h @ ebp-0x4
│           0x00401020      55             push ebp
│           0x00401021      8bec           mov ebp, esp
│           0x00401023      51             push ecx
│           0x00401024      c745fc0000..   mov dword [var_4h], 0
│           ; CODE XREF from fcn.00401020 @ 0x401041(x)
│       ┌─> 0x0040102b      8b4508         mov eax, dword [arg_8h]
│       ╎   0x0040102e      0345fc         add eax, dword [var_4h]
│       ╎   0x00401031      0fbe08         movsx ecx, byte [eax]
│       ╎   0x00401034      85c9           test ecx, ecx
│      ┌──< 0x00401036      740b           je 0x401043
│      │╎   0x00401038      8b55fc         mov edx, dword [var_4h]
│      │╎   0x0040103b      83c201         add edx, 1
│      │╎   0x0040103e      8955fc         mov dword [var_4h], edx
│      │└─< 0x00401041      ebe8           jmp 0x40102b
│      │    ; CODE XREF from fcn.00401020 @ 0x401036(x)
│      └──> 0x00401043      8b45fc         mov eax, dword [var_4h]
│           0x00401046      8be5           mov esp, ebp
│           0x00401048      5d             pop ebp
└           0x00401049      c3             ret
[0x00401020]> s fcn.00401000
[0x00401000]> pdf
            ;-- section..text:
            ; CALL XREF from fcn.00401050 @ 0x401066(x)
┌ 21: fcn.00401000 ();
│           0x00401000      55             push ebp                    ; [00] -r-x section size 4096 named .text
│           0x00401001      8bec           mov ebp, esp
│           0x00401003      b857000780     mov eax, 0x80070057         ; 'W'
│           0x00401008      8bd0           mov edx, eax
│           0x0040100a      6633c2         xor ax, dx
│           0x0040100d      c1c004         rol eax, 4
│           0x00401010      66d1e8         shr ax, 1
│           0x00401013      5d             pop ebp
└           0x00401014      c3             ret
[0x00401000]> exit

┌──(pyr2)─(kali㉿kali)-[~/Downloads/FLAREOn_2017]
└─$ speakeasy -a 'x86' -t 02/IgniteMe.exe -m -o "speakeasy_report" -d dmp.zip
* exec: module_entry
0x4011c3: 'KERNEL32.GetStdHandle(0xfffffff6)' -> 0xf001
0x4011d0: 'KERNEL32.GetStdHandle(0xfffffff5)' -> 0xf002
0x4011ef: 'KERNEL32.WriteFile(0xf002, 0x403028, 0x13, 0x1211fe0, 0x0)' -> 0x0
0x40114b: 'KERNEL32.ReadFile(0xf001, 0x1211ec8, 0x104, 0x1211fcc, 0x0)' -> 0x0
0x401232: 'KERNEL32.WriteFile(0xf002, 0x403048, 0x24, 0x1211fe0, 0x0)' -> 0x0
0x40123a: 'KERNEL32.ExitProcess(0x0)' -> 0x0
* Finished emulating
* Saving emulation report to speakeasy_report
* Saving memory dump archive to dmp.zip

┌──(kali㉿kali)-[~/Downloads/FLAREOn_2017]
└─$ source ~/Documents/reverse/pyr2/bin/activate

┌──(pyr2)─(kali㉿kali)-[~/Downloads/FLAREOn_2017]
└─$ unzip dmp.zip
Archive:  dmp.zip
  inflating: emu.module.IgniteMe.0x400000.mem
  inflating: speakeasy_manifest.json

┌──(pyr2)─(kali㉿kali)-[~/Downloads/FLAREOn_2017]
└─$ strings emu.module.IgniteMe.0x400000.mem
!This program cannot be run in DOS mode.
RichQ
.text
`.rdata
@.data
hx0@
h(0@
h<0@
Qj$hH0@
GetStdHandle
ReadFile
WriteFile
ExitProcess
KERNEL32.dll
&IE*
xD+l]^E
+DonV   _EGs&
G1v3 m3 t3h fl4g:
G00d j0b!
N0t t00 h0t R we? 7ry 4ga1nz plzzz!

┌──(pyr2)─(kali㉿kali)-[~/Downloads/FLAREOn_2017]
└─$
```

```c
__int16 sub_401000() // return 0x700004
{
  return (unsigned __int16)__ROL4__(-2147024896, 4) >> 1;
}

int __cdecl sub_401020(int a1) // strlen
{
  int i; // [esp+0h] [ebp-4h]

  for ( i = 0; *(_BYTE *)(i + a1); ++i )
    ;
  return i;
}

int sub_401050()
{
  int v1; // [esp+0h] [ebp-Ch]
  int i; // [esp+4h] [ebp-8h]
  unsigned int j; // [esp+4h] [ebp-8h]
  char v4; // [esp+Bh] [ebp-1h]

  v1 = sub_401020(byte_403078);
  v4 = sub_401000();
  for ( i = v1 - 1; i >= 0; --i )
  {
    byte_403180[i] = v4 ^ byte_403078[i];
    v4 = byte_403078[i];
  }
  for ( j = 0; j < 0x27; ++j )
  {
    if ( byte_403180[j] != (unsigned __int8)byte_403000[j] )
      return 0;
  }
  return 1;
}
```

Okay so challenge is easy:

1. Ask for password
2. Get password length
3. Get first byte of the key `0x04`
4. XOR with byte key
5. Last data byte become the key
6. Go to step 4 while there is data
7. Compare encrypted flag with encrypted data

```
C:\Users\CSU1\Downloads>C:\ProgramFiles\x86\c\bin\gdb.exe IgniteMe.exe
GNU gdb (GDB) 8.2.1
Copyright (C) 2018 Free Software Foundation, Inc.
License GPLv3+: GNU GPL version 3 or later <http://gnu.org/licenses/gpl.html>
This is free software: you are free to change and redistribute it.
There is NO WARRANTY, to the extent permitted by law.
Type "show copying" and "show warranty" for details.
This GDB was configured as "i686-w64-mingw32".
Type "show configuration" for configuration details.
For bug reporting instructions, please see:
<http://www.gnu.org/software/gdb/bugs/>.
Find the GDB manual and other documentation resources online at:
    <http://www.gnu.org/software/gdb/documentation/>.

For help, type "help".
Type "apropos word" to search for commands related to "word"...
Reading symbols from IgniteMe.exe...(no debugging symbols found)...done.
(gdb) i file
Symbols from "C:\Users\CSU1\Downloads\IgniteMe.exe".
Local exec file:
        `C:\Users\CSU1\Downloads\IgniteMe.exe', file type pei-i386.
        Entry point: 0x4011b0
        0x00401000 - 0x0040123e is .text
        0x00402000 - 0x00402180 is .rdata
        0x00403000 - 0x00403200 is .data
(gdb) i functions
All defined functions:
(gdb) b *0x00401000
Breakpoint 1 at 0x401000
(gdb) r
Starting program: C:\Users\CSU1\Downloads\IgniteMe.exe
[New Thread 28124.0x634c]
[New Thread 28124.0xb0c]
[New Thread 28124.0x45a4]
[New Thread 28124.0x4e8]
G1v3 m3 t3h fl4g: abcdefg

Thread 1 hit Breakpoint 1, 0x00401000 in ?? ()
(gdb) disass 0x00401000,+25
Dump of assembler code from 0x401000 to 0x401019:
=> 0x00401000:  push   %ebp
   0x00401001:  mov    %esp,%ebp
   0x00401003:  mov    $0x80070057,%eax
   0x00401008:  mov    %eax,%edx
   0x0040100a:  xor    %dx,%ax
   0x0040100d:  rol    $0x4,%eax
   0x00401010:  shr    %ax
   0x00401013:  pop    %ebp
   0x00401014:  ret
   0x00401015:  int3
   0x00401016:  int3
   0x00401017:  int3
   0x00401018:  int3
End of assembler dump.
(gdb) si
0x00401001 in ?? ()
(gdb) si
0x00401003 in ?? ()
(gdb) si
0x00401008 in ?? ()
(gdb) si
0x0040100a in ?? ()
(gdb) si
0x0040100d in ?? ()
(gdb) si
0x00401010 in ?? ()
(gdb) si
0x00401013 in ?? ()
(gdb) i r eax
eax            0x700004            7340036
(gdb) i r al
al             0x4                 4
(gdb)
```

```python
with open('02/IgniteMe.exe', 'rb') as file:
    file.seek(0x0a00)
    encrypted_flag = file.read(0x27)

key = 4
flag = bytearray()
for char in encrypted_flag[::-1]:
    key ^= char
    flag.append(key)

print(flag[::-1]) # bytearray(b'R_y0u_H0t_3n0ugH_t0_1gn1t3@flare-on.com')
```

```
┌──(pyr2)─(kali㉿kali)-[~/Downloads/FLAREOn_2017]
└─$ ProgramExecutableAnalyzer.py 03/greek_to_me.exe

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
Address PE magic bytes    0000003c-00000040    b8000000                                 ....                 PE offset: 184

************************************************************** Rich Headers ***************************************************************

Checksum                  0000016c-00000170    937f709e                                 ..p.                 2658172819
Calcul checksum           0000016c-00000170    9e707f93                                 .p..                 Valid checksum
Rich header               00000138-0000016c    00010000                                 ....                 [---] Unmarked objects

*************************************************************** NT Headers ****************************************************************

PE magic bytes            000000b8-000000bc    50450000                                 PE..                 Program Executable magic (PE)

************************************************************** File Headers ***************************************************************

Machine                   000000bc-000000be    4c01                                     L.                   Intel I386/I486/I586
Number of sections        000000be-000000c0    0200                                     ..                   2 sections
DateTimeStamp             000000c0-000000c4    e1046159                                 ..aY                 Sat Jul  8 18:14:25 2017
Size Optional Header      000000cc-000000ce    e000                                     ..                   Optional headers size: 224
Characteristics           000000ce-000000d0    0301                                     ..                   Image only - No relocations
Characteristics           000000ce-000000d0    0301                                     ..                   Image only - can be run
Characteristics           000000ce-000000d0    0301                                     ..                   32 bit word architecture
Characteristics           000000ce-000000d0    0301                                     ..                   No debug informations


************************************************************ Optional Headers *************************************************************

Magic                     000000d0-000000d2    0b01                                     ..                   PE32 magic
MajorVersion              000000d2-000000d3    0e                                       .                    Major linker version: 14
MinorVersion              000000d3-000000d4    0a                                       .                    Minor linker version: 10
SizeOfCode                000000d4-000000d8    00040000                                 ....                 .text section size: 1024
SizeInitData              000000d8-000000dc    00020000                                 ....                 .data section size: 512
SizeUnInitData            000000dc-000000e0    00000000                                 ....                 .bss section size: 0
AddressEntryPoint         000000e0-000000e4    00100000                                 ....                 _start position: 4096
BaseOfCode                000000e4-000000e8    00100000                                 ....                 .text position: 4096
BaseOfData                000000e8-000000ec    00200000                                 . ..                 .data position: 8192
ImageBase                 000000ec-000000f0    00004000                                 ..@.                 Loaded position: (4194304)
SectionAlignment          000000f0-000000f4    00100000                                 ....                 Section alignment: 4096
FileAlignment             000000f4-000000f8    00020000                                 ....                 File alignment: 512
MajorOsVersion            000000f8-000000fa    0500                                     ..                   Major OS version: 5
MinorOsVersion            000000fa-000000fc    0000                                     ..                   Minor OS version: 0
MajorImageVersion         000000fc-000000fe    0000                                     ..                   Maj Image version: 0
MinorImageVersion         000000fe-00000100    0000                                     ..                   Min Image version: 0
MajorSubsystemVersion     00000100-00000102    0500                                     ..                   Maj SubSystem version: 5
MinorSubsystemVersion     00000102-00000104    0000                                     ..                   Min SubSystem version: 0
Win32VersionValue         00000104-00000108    00000000                                 ....                 Win32 version: 0
SizeOfImage               00000108-0000010c    00300000                                 .0..                 Image (memory) size: 12288
SizeOfHeaders             0000010c-00000110    00020000                                 ....                 Headers size: 512
CheckSum                  00000110-00000114    00000000                                 ....                 Checksum: 0
Subsystem                 00000114-00000116    0300                                     ..                   Windows console subsystem
DllCharacteristics        00000116-00000118    0080                                     ..                   Terminal Server aware
SizeOfStackReserve        00000118-0000011c    00001000                                 ....                 1048576 bytes reserved (stack)
SizeOfStackCommit         0000011c-00000120    00100000                                 ....                 Stack commit size: 4096
SizeOfHeapReserve         00000120-00000124    00001000                                 ....                 1048576 bytes reserved (heap)
SizeOfHeapCommit          00000128-0000012c    00100000                                 ....                 Heap commit size: 4096

************************************************************ Data Directories *************************************************************

ExportSymbolsTable        00000130-00000138    0000000000000000                         ........             Size: 0 ; RVA: 0
ImportSymbolsTable        00000138-00000140    8020000028000000                         . ..(...             Size: 40 ; RVA: 8320
ResourceTable             00000140-00000148    0000000000000000                         ........             Size: 0 ; RVA: 0
ExceptionTable            00000148-00000150    0000000000000000                         ........             Size: 0 ; RVA: 0
CertificateTable          00000150-00000158    0000000000000000                         ........             Size: 0 ; RVA: 0
BaseRelocationTable       00000158-00000160    0000000000000000                         ........             Size: 0 ; RVA: 0
DebuggingInformation      00000160-00000168    0000000000000000                         ........             Size: 0 ; RVA: 0
ArchitectureData          00000168-00000170    0000000000000000                         ........             Size: 0 ; RVA: 0
GlobalPointerRegister     00000170-00000178    0000000000000000                         ........             Size: 0 ; RVA: 0
ThreadStorageTable        00000178-00000180    0000000000000000                         ........             Size: 0 ; RVA: 0
LoadConfigurationTable    00000180-00000188    0000000000000000                         ........             Size: 0 ; RVA: 0
BoundImportTable          00000188-00000190    0000000000000000                         ........             Size: 0 ; RVA: 0
ImportAddressTable        00000190-00000198    0020000030000000                         . ..0...             Size: 48 ; RVA: 8192
DelayImportDescriptor     00000198-000001a0    0000000000000000                         ........             Size: 0 ; RVA: 0
CLR_Header                000001a0-000001a8    0000000000000000                         ........             Size: 0 ; RVA: 0
Reserved                  000001a8-000001b0    0000000000000000                         ........             Size: 0 ; RVA: 0

**************************************************************** Sections *****************************************************************

Section .text             000001b8-000001bc    6c020000                                 l...                 Physical address: 620
Section .text             000001bc-000001c0    00100000                                 ....                 Virtual address: 4096
Section .text             000001c0-000001c4    00040000                                 ....                 Size of data: 1024
Section .text             000001c4-000001c8    00020000                                 ....                 Data address: 512
Section .text             000001d4-000001d8    200000c0                                  ...                 Executable code
Section .text             000001d4-000001d8    200000c0                                  ...                 Read permissions
Section .text             000001d4-000001d8    200000c0                                  ...                 Write permissions
Entry point section       000001d4-000001d8    200000c0                                  ...                 .text
Section .rdata            000001e0-000001e4    e4000000                                 ....                 Physical address: 228
Section .rdata            000001e4-000001e8    00200000                                 . ..                 Virtual address: 8192
Section .rdata            000001e8-000001ec    00020000                                 ....                 Size of data: 512
Section .rdata            000001ec-000001f0    00060000                                 ....                 Data address: 1536
Section .rdata            000001fc-00000200    40000040                                 @..@                 Initialized data
Section .rdata            000001fc-00000200    40000040                                 @..@                 Read permissions

*********************************************************** Functions imported ************************************************************

DateTimeStamp             00000684-00000688    00000000                                 ....                 Thu Jan  1 01:00:00 1970
Name                      000006d8-000006e2    5753325f33322e646c6c                     WS2_32.dll
Ordinal                   000006a8-000006ac    01000080                                 ....                 0x1
Ordinal                   000006a8-000006ac    02000080                                 ....                 0x2
Ordinal                   000006a8-000006ac    03000080                                 ....                 0x3
Ordinal                   000006a8-000006ac    09000080                                 ....                 0x9
Ordinal                   000006a8-000006ac    0b000080                                 ....                 0xb
Ordinal                   000006a8-000006ac    0d000080                                 ....                 0xd
Ordinal                   000006a8-000006ac    10000080                                 ....                 0x10
Ordinal                   000006a8-000006ac    13000080                                 ....                 0x13
Ordinal                   000006a8-000006ac    17000080                                 ....                 0x17
Ordinal                   000006a8-000006ac    73000080                                 s...                 0x73
Ordinal                   000006a8-000006ac    74000080                                 t...                 0x74
DateTimeStamp             00000698-0000069c    00000000                                 ....                 Thu Jan  1 01:00:00 1970

┌──(pyr2)─(kali㉿kali)-[~/Downloads/FLAREOn_2017]
└─$ speakeasy -a 'x86' -t 03/greek_to_me.exe -m -o "speakeasy_report" -d dmp.zip
* exec: module_entry
0x40113c: 'WS2_32.WSAStartup(0x202, 0x1211e1c)' -> 0x0
0x401157: 'WS2_32.socket("AF_INET", "SOCK_STREAM", 0x6)' -> 0x4
0x40116d: 'WS2_32.inet_addr("127.0.0.1")' -> 0x100007f
0x40117b: 'WS2_32.htons(0x8ae)' -> 0xae08
0x40118c: 'WS2_32.bind(0x4, "127.0.0.1:2222", 0x10)' -> 0x0
0x40119d: 'WS2_32.listen(0x4, 0x7fffffff)' -> 0x0
0x4011ad: 'WS2_32.accept(0x4, 0x0, 0x0)' -> 0x8
0x4011c2: 'WS2_32.recv(0x8, 0x1211fd8, 0x4, 0x0)' -> 0x4
0x401077: 'WS2_32.send(0x8, 0x402030, 0x14, 0x0)' -> 0x14
0x401110: 'WS2_32.closesocket(0x8)' -> 0x0
0x401116: 'WS2_32.WSACleanup()' -> 0x0
* Finished emulating
* Saving memory dump archive to dmp.zip
* Saving emulation report to speakeasy_report

┌──(pyr2)─(kali㉿kali)-[~/Downloads/FLAREOn_2017]
└─$

[0x00401000]> agc
┌────────────────────┐
│  entry0            │
└────────────────────┘
      t
      │
      │
┌────────────────────┐
│  fcn.00401008      │
└────────────────────┘
[0x00401000]> s fcn.00401008
[0x00401008]> agc
                                                             ┌────────────────────┐
                                                             │  fcn.00401008      │
                                                             └────────────────────┘
                                                                   v
                                                                   │
      ┌────────────────────────────────────────────────────────────│
      │                         ┌──────────────────────────────────│
      │                         │                         ┌────────│
      │                         │                         │        │──────────────────────┐
      │                         │                         │        └──────────────────────────────────────────────────────────────┐
      │                         │                         │                               │                                       │
┌────────────────────┐    ┌────────────────────┐    ┌───────────────────────────┐   ┌──────────────────────────────────┐    ┌─────────────────────────────────┐
│  fcn.00401121      │    │  fcn.004011e6      │    │  sym.imp.WS2_32.dll_send  │   │  sym.imp.WS2_32.dll_closesocket  │    │  sym.imp.WS2_32.dll_WSACleanup  │
└────────────────────┘    └────────────────────┘    └───────────────────────────┘   └──────────────────────────────────┘    └─────────────────────────────────┘
[0x00401008]> s fcn.004011e6
[0x004011e6]> agc
[0x004011e6]> s fcn.00401121
[0x00401121]> pdf
            ; CALL XREF from fcn.00401008 @ 0x401015(x)
┌ 197: fcn.00401121 (char *buf);
│           ; arg char *buf @ ebp+0x8
│           ; var uint32_t var_ch @ ebp-0xc
│           ; var u_short var_eh @ ebp-0xe
│           ; var sockaddr *name @ ebp-0x10
│           ; var LPWSADATA lpWSAData @ ebp-0x1a0
│           0x00401121      55             push ebp
│           0x00401122      8bec           mov ebp, esp
│           0x00401124      81eca0010000   sub esp, 0x1a0
│           0x0040112a      8d8560feffff   lea eax, [lpWSAData]
│           0x00401130      50             push eax                    ; LPWSADATA lpWSAData
│           0x00401131      6802020000     push 0x202                  ; 514 ; WORD wVersionRequested
│           0x00401136      ff1524204000   call dword [sym.imp.WS2_32.dll_WSAStartup] ; 0x402024 ; "s" ; int WSAStartup(WORD wVersionRequested, LPWSADATA lpWSAData)
│           0x0040113c      85c0           test eax, eax
│       ┌─< 0x0040113e      7407           je 0x401147
│       │   0x00401140      33c0           xor eax, eax
│      ┌──< 0x00401142      e99b000000     jmp 0x4011e2
│      ││   ; CODE XREF from fcn.00401121 @ 0x40113e(x)
│      │└─> 0x00401147      56             push esi
│      │    0x00401148      57             push edi
│      │    0x00401149      6a06           push 6                      ; 6 ; int protocol
│      │    0x0040114b      6a01           push 1                      ; 1 ; int type
│      │    0x0040114d      6a02           push 2                      ; 2
│      │    0x0040114f      5f             pop edi
│      │    0x00401150      57             push edi                    ; int af
│      │    0x00401151      ff1520204000   call dword [sym.imp.WS2_32.dll_socket] ; 0x402020 ; SOCKET socket(int af, int type, int protocol)
│      │    0x00401157      8bf0           mov esi, eax
│      │    0x00401159      83feff         cmp esi, 0xffffffff
│      │┌─< 0x0040115c      747a           je 0x4011d8
│      ││   0x0040115e      6874204000     push str.127.0.0.1          ; 0x402074 ; "127.0.0.1"
│      ││   0x00401163      66897df0       mov word [name], di
│      ││   0x00401167      ff1510204000   call dword [sym.imp.WS2_32.dll_inet_addr] ; 0x402010 ; unsigned long inet_addr(const char *cp)
│      ││   0x0040116d      68ae080000     push 0x8ae                  ; 2222 ; u_short hostshort
│      ││   0x00401172      8945f4         mov dword [var_ch], eax
│      ││   0x00401175      ff150c204000   call dword [sym.imp.WS2_32.dll_htons] ; 0x40200c ; "\t" ; u_short htons(u_short hostshort)
│      ││   0x0040117b      668945f2       mov word [var_eh], ax
│      ││   0x0040117f      8d45f0         lea eax, [name]
│      ││   0x00401182      6a10           push 0x10                   ; 16 ; int namelen
│      ││   0x00401184      50             push eax                    ; const sockaddr *name
│      ││   0x00401185      56             push esi                    ; SOCKET s
│      ││   0x00401186      ff1504204000   call dword [sym.imp.WS2_32.dll_bind] ; 0x402004 ; int bind(SOCKET s, const sockaddr *name, int namelen)
│      ││   0x0040118c      83f8ff         cmp eax, 0xffffffff
│     ┌───< 0x0040118f      7440           je 0x4011d1
│     │││   0x00401191      68ffffff7f     push 0x7fffffff             ; int backlog
│     │││   0x00401196      56             push esi                    ; SOCKET s
│     │││   0x00401197      ff1514204000   call dword [sym.imp.WS2_32.dll_listen] ; 0x402014 ; "\r" ; int listen(SOCKET s, int backlog)
│     │││   0x0040119d      83f8ff         cmp eax, 0xffffffff
│    ┌────< 0x004011a0      742f           je 0x4011d1
│    ││││   0x004011a2      6a00           push 0
│    ││││   0x004011a4      6a00           push 0
│    ││││   0x004011a6      56             push esi                    ; SOCKET s
│    ││││   0x004011a7      ff1500204000   call dword [sym.imp.WS2_32.dll_accept] ; 0x402000 ; SOCKET accept(SOCKET s, sockaddr *addr, int *addrlen)
│    ││││   0x004011ad      8bf8           mov edi, eax
│    ││││   0x004011af      83ffff         cmp edi, 0xffffffff
│   ┌─────< 0x004011b2      741d           je 0x4011d1
│   │││││   0x004011b4      6a00           push 0
│   │││││   0x004011b6      6a04           push 4                      ; 4 ; int len
│   │││││   0x004011b8      ff7508         push dword [buf]            ; char *buf
│   │││││   0x004011bb      57             push edi                    ; SOCKET s
│   │││││   0x004011bc      ff1518204000   call dword [sym.imp.WS2_32.dll_recv] ; 0x402018 ; int recv(SOCKET s, char *buf, int len, int flags)
│   │││││   0x004011c2      85c0           test eax, eax
│  ┌──────< 0x004011c4      7e04           jle 0x4011ca
│  ││││││   0x004011c6      8bc7           mov eax, edi
│ ┌───────< 0x004011c8      eb16           jmp 0x4011e0
│ │││││││   ; CODE XREF from fcn.00401121 @ 0x4011c4(x)
│ │└──────> 0x004011ca      57             push edi                    ; SOCKET s
│ │ │││││   0x004011cb      ff1508204000   call dword [sym.imp.WS2_32.dll_closesocket] ; 0x402008 ; int closesocket(SOCKET s)
│ │ │││││   ; CODE XREFS from fcn.00401121 @ 0x40118f(x), 0x4011a0(x), 0x4011b2(x)
│ │ └└└───> 0x004011d1      56             push esi                    ; SOCKET s
│ │    ││   0x004011d2      ff1508204000   call dword [sym.imp.WS2_32.dll_closesocket] ; 0x402008 ; int closesocket(SOCKET s)
│ │    ││   ; CODE XREF from fcn.00401121 @ 0x40115c(x)
│ │    │└─> 0x004011d8      ff1528204000   call dword [sym.imp.WS2_32.dll_WSACleanup] ; 0x402028 ; "t" ; int WSACleanup(void)
│ │    │    0x004011de      33c0           xor eax, eax
│ │    │    ; CODE XREF from fcn.00401121 @ 0x4011c8(x)
│ └───────> 0x004011e0      5f             pop edi
│      │    0x004011e1      5e             pop esi
│      │    ; CODE XREF from fcn.00401121 @ 0x401142(x)
│      └──> 0x004011e2      8be5           mov esp, ebp
│           0x004011e4      5d             pop ebp
└           0x004011e5      c3             ret
[0x00401121]> agf
[0x00401121]>  # fcn.00401121 (char *buf);

                   ┌───────────────────────────────────────────────────────────────┐
                   │  0x401121                                                     │
                   │   ; CALL XREF from fcn.00401008 @ 0x401015(x)                 │
                   │ 197: fcn.00401121 (char *buf);                                │
                   │ ; arg char *buf @ ebp+0x8                                     │
                   │ ; var uint32_t var_ch @ ebp-0xc                               │
                   │ ; var u_short var_eh @ ebp-0xe                                │
                   │ ; var sockaddr *name @ ebp-0x10                               │
                   │ ; var LPWSADATA lpWSAData @ ebp-0x1a0                         │
                   │ push ebp                                                      │
                   │ mov ebp, esp                                                  │
                   │ sub esp, 0x1a0                                                │
                   │ lea eax, [lpWSAData]                                          │
                   │ ; LPWSADATA lpWSAData                                         │
                   │ push eax                                                      │
                   │ ; WORD wVersionRequested                                      │
                   │ ; 514                                                         │
                   │ push 0x202                                                    │
                   │ ; 0x402024                                                    │
                   │ ; "s"                                                         │
                   │ ; int WSAStartup(WORD wVersionRequested, LPWSADATA lpWSAData) │
                   │ call dword [sym.imp.WS2_32.dll_WSAStartup];[oa]               │
                   │ test eax, eax                                                 │
                   │ je 0x401147                                                   │
                   └───────────────────────────────────────────────────────────────┘
                           f t
                           │ │
                           │ └─────────────────────────────────────────┐
    ┌──────────────────────┘                                           │
    │                                                                  │
┌────────────────────┐                                             ┌─────────────────────────────────────────────────┐
│  0x401140          │                                             │  0x401147                                       │
│ xor eax, eax       │                                             │ ; CODE XREF from fcn.00401121 @ 0x40113e(x)     │
│ jmp 0x4011e2       │                                             │ push esi                                        │
└────────────────────┘                                             │ push edi                                        │
    v                                                              │ ; int protocol                                  │
    │                                                              │ ; 6                                             │
    │                                                              │ push 6                                          │
    │                                                              │ ; int type                                      │
    │                                                              │ ; 1                                             │
    │                                                              │ push 1                                          │
    │                                                              │ ; 2                                             │
    │                                                              │ push 2                                          │
    │                                                              │ pop edi                                         │
    │                                                              │ ; int af                                        │
    │                                                              │ push edi                                        │
    │                                                              │ ; 0x402020                                      │
    │                                                              │ ; SOCKET socket(int af, int type, int protocol) │
    │                                                              │ call dword [sym.imp.WS2_32.dll_socket];[ob]     │
    │                                                              │ mov esi, eax                                    │
    │                                                              │ cmp esi, 0xffffffff                             │
    │                                                              │ je 0x4011d8                                     │
    │                                                              └─────────────────────────────────────────────────┘
    │                                                                      f t
    │                                                                      │ │
    └──────┐                                                               │ │
           │                                                               │ └───────────────────────────────┐
           │                                       ┌───────────────────────┘                                 │
           │                                       │                                                         │
           │                                   ┌─────────────────────────────────────────────────────────┐   │
           │                                   │  0x40115e                                               │   │
           │                                   │ ; 0x402074                                              │   │
           │                                   │ ; "127.0.0.1"                                           │   │
           │                                   │ push str.127.0.0.1                                      │   │
           │                                   │ mov word [name], di                                     │   │
           │                                   │ ; 0x402010                                              │   │
           │                                   │ ; unsigned long inet_addr(const char *cp)               │   │
           │                                   │ call dword [sym.imp.WS2_32.dll_inet_addr];[oc]          │   │
           │                                   │ ; u_short hostshort                                     │   │
           │                                   │ ; 2222                                                  │   │
           │                                   │ push 0x8ae                                              │   │
           │                                   │ mov dword [var_ch], eax                                 │   │
           │                                   │ ; 0x40200c                                              │   │
           │                                   │ ; "\t"                                                  │   │
           │                                   │ ; u_short htons(u_short hostshort)                      │   │
           │                                   │ call dword [sym.imp.WS2_32.dll_htons];[od]              │   │
           │                                   │ mov word [var_eh], ax                                   │   │
           │                                   │ lea eax, [name]                                         │   │
           │                                   │ ; int namelen                                           │   │
           │                                   │ ; 16                                                    │   │
           │                                   │ push 0x10                                               │   │
           │                                   │ ; const sockaddr *name                                  │   │
           │                                   │ push eax                                                │   │
           │                                   │ ; SOCKET s                                              │   │
           │                                   │ push esi                                                │   │
           │                                   │ ; 0x402004                                              │   │
           │                                   │ ; int bind(SOCKET s, const sockaddr *name, int namelen) │   │
           │                                   │ call dword [sym.imp.WS2_32.dll_bind];[oe]               │   │
           │                                   │ cmp eax, 0xffffffff                                     │   │
           │                                   │ je 0x4011d1                                             │   │
           │                                   └─────────────────────────────────────────────────────────┘   │
           │                                           f t                                                   │
           │                                           │ │                                                   │
           │                                           │ └───────────────────────────────────────────────┐   │
           │                                           └───┐                                             │   │
           │                                               │                                             │   │
           │                                           ┌─────────────────────────────────────────────┐   │   │
           │                                           │  0x401191                                   │   │   │
           │                                           │ ; int backlog                               │   │   │
           │                                           │ push 0x7fffffff                             │   │   │
           │                                           │ ; SOCKET s                                  │   │   │
           │                                           │ push esi                                    │   │   │
           │                                           │ ; 0x402014                                  │   │   │
           │                                           │ ; "\r"                                      │   │   │
           │                                           │ ; int listen(SOCKET s, int backlog)         │   │   │
           │                                           │ call dword [sym.imp.WS2_32.dll_listen];[of] │   │   │
           │                                           │ cmp eax, 0xffffffff                         │   │   │
           │                                           │ je 0x4011d1                                 │   │   │
           │                                           └─────────────────────────────────────────────┘   │   │
           │                                                   f t                                       │   │
           │                                                   │ │                                       │   │
           │                                                   │ └───────────────────────────────────┐   │   │
           │                               ┌───────────────────┘                                     │   │   │
           │                               │                                                         │   │   │
           │                           ┌─────────────────────────────────────────────────────────┐   │   │   │
           │                           │  0x4011a2                                               │   │   │   │
           │                           │ push 0                                                  │   │   │   │
           │                           │ push 0                                                  │   │   │   │
           │                           │ ; SOCKET s                                              │   │   │   │
           │                           │ push esi                                                │   │   │   │
           │                           │ ; 0x402000                                              │   │   │   │
           │                           │ ; SOCKET accept(SOCKET s, sockaddr *addr, int *addrlen) │   │   │   │
           │                           │ call dword [sym.imp.WS2_32.dll_accept];[og]             │   │   │   │
           │                           │ mov edi, eax                                            │   │   │   │
           │                           │ cmp edi, 0xffffffff                                     │   │   │   │
           │                           │ je 0x4011d1                                             │   │   │   │
           │                           └─────────────────────────────────────────────────────────┘   │   │   │
           │                                   f t                                                   │   │   │
           │                                   │ │                                                   │   │   │
           │                                   │ └───────────────────────────────────────────────┐   │   │   │
           │           ┌───────────────────────┘                                                 │   │   │   │
           │           │                                                                         │   │   │   │
           │       ┌─────────────────────────────────────────────────────┐                       │   │   │   │
           │       │  0x4011b4                                           │                       │   │   │   │
           │       │ push 0                                              │                       │   │   │   │
           │       │ ; int len                                           │                       │   │   │   │
           │       │ ; 4                                                 │                       │   │   │   │
           │       │ push 4                                              │                       │   │   │   │
           │       │ ; char *buf                                         │                       │   │   │   │
           │       │ push dword [buf]                                    │                       │   │   │   │
           │       │ ; SOCKET s                                          │                       │   │   │   │
           │       │ push edi                                            │                       │   │   │   │
           │       │ ; 0x402018                                          │                       │   │   │   │
           │       │ ; int recv(SOCKET s, char *buf, int len, int flags) │                       │   │   │   │
           │       │ call dword [sym.imp.WS2_32.dll_recv];[oh]           │                       │   │   │   │
           │       │ test eax, eax                                       │                       │   │   │   │
           │       │ jle 0x4011ca                                        │                       │   │   │   │
           │       └─────────────────────────────────────────────────────┘                       │   │   │   │
           │               f t                                                                   │   │   │   │
           │               │ │                                                                   │   │   │   │
           │               │ └───────────────┐                                                   │   │   │   │
           │       ┌───────┘                 │                                                   │   │   │   │
           │       │                         │                                                   │   │   │   │
           │   ┌────────────────────┐    ┌──────────────────────────────────────────────────┐    │   │   │   │
           │   │  0x4011c6          │    │  0x4011ca                                        │    │   │   │   │
           │   │ mov eax, edi       │    │ ; SOCKET s                                       │    │   │   │   │
           │   │ jmp 0x4011e0       │    │ ; CODE XREF from fcn.00401121 @ 0x4011c4(x)      │    │   │   │   │
           │   └────────────────────┘    │ push edi                                         │    │   │   │   │
           │       v                     │ ; 0x402008                                       │    │   │   │   │
           │       │                     │ ; int closesocket(SOCKET s)                      │    │   │   │   │
           │       │                     │ call dword [sym.imp.WS2_32.dll_closesocket];[oi] │    │   │   │   │
           │       │                     └──────────────────────────────────────────────────┘    │   │   │   │
           │       │                         v                                                   │   │   │   │
           │       │                         │                                                   │   │   │   │
           │       └─┐                       │                                                   │   │   │   │
           │         │               ┌───────┘                                                   │   │   │   │
           │         │               │ ┌─────────────────────────────────────────────────────────┘   │   │   │
           │         │               │ │ ┌───────────────────────────────────────────────────────────┘   │   │
           │         │               │ │ │ ┌─────────────────────────────────────────────────────────────┘   │
           │         │               │ │ │ │                                                                 │
           │         │         ┌────────────────────────────────────────────────────────────────────────┐    │
           │         │         │  0x4011d1                                                              │    │
           │         │         │ ; SOCKET s                                                             │    │
           │         │         │ ; CODE XREFS from fcn.00401121 @ 0x40118f(x), 0x4011a0(x), 0x4011b2(x) │    │
           │         │         │ push esi                                                               │    │
           │         │         │ ; 0x402008                                                             │    │
           │         │         │ ; int closesocket(SOCKET s)                                            │    │
           │         │         │ call dword [sym.imp.WS2_32.dll_closesocket];[oi]                       │    │
           │         │         └────────────────────────────────────────────────────────────────────────┘    │
           │         │             v                                                                         │
           │         │             │                                                                         │
           │         │             └─────────────────────────────────┐                                       │
           │         │                                               │ ┌─────────────────────────────────────┘
           │         │                                               │ │
           │         │                                         ┌─────────────────────────────────────────────────┐
           │         │                                         │  0x4011d8                                       │
           │         │                                         │ ; CODE XREF from fcn.00401121 @ 0x40115c(x)     │
           │         │                                         │ ; 0x402028                                      │
           │         │                                         │ ; "t"                                           │
           │         │                                         │ ; int WSACleanup(void)                          │
           │         │                                         │ call dword [sym.imp.WS2_32.dll_WSACleanup];[oj] │
           │         │                                         │ xor eax, eax                                    │
           │         │                                         └─────────────────────────────────────────────────┘
           │         │                                             v
           │         │                                             │
           │         │               ┌─────────────────────────────┘
           │         └─────────────────┐
           │                         │ │
           │                   ┌─────────────────────────────────────────────┐
           │                   │  0x4011e0                                   │
           │                   │ ; CODE XREF from fcn.00401121 @ 0x4011c8(x) │
           │                   │ pop edi                                     │
           │                   │ pop esi                                     │
           │                   └─────────────────────────────────────────────┘
           │                       v
           │                       │
           │    ┌──────────────────┘
           └──────┐
                │ │
          ┌─────────────────────────────────────────────┐
          │  0x4011e2                                   │
          │ ; CODE XREF from fcn.00401121 @ 0x401142(x) │
          │ mov esp, ebp                                │
          │ pop ebp                                     │
          │ ret                                         │
          └─────────────────────────────────────────────┘
[0x00401121]> s fcn.004011e6
[0x004011e6]> pdf
            ; CALL XREF from fcn.00401008 @ 0x401054(x)
┌ 134: fcn.004011e6 (int32_t arg_8h, int32_t arg_ch);
│           ; arg int32_t arg_8h @ ebp+0x8
│           ; arg int32_t arg_ch @ ebp+0xc
│           ; var int32_t var_4h @ ebp-0x4
│           0x004011e6      55             push ebp
│           0x004011e7      8bec           mov ebp, esp
│           0x004011e9      51             push ecx
│           0x004011ea      8b550c         mov edx, dword [arg_ch]
│           0x004011ed      b9ff000000     mov ecx, 0xff               ; 255
│           0x004011f2      894dfc         mov dword [var_4h], ecx
│           0x004011f5      85d2           test edx, edx
│       ┌─< 0x004011f7      7451           je 0x40124a
│       │   0x004011f9      53             push ebx
│       │   0x004011fa      8b5d08         mov ebx, dword [arg_8h]
│       │   0x004011fd      56             push esi
│       │   0x004011fe      57             push edi
│       │   0x004011ff      6a14           push 0x14                   ; 20
│       │   0x00401201      58             pop eax
│       │   ; CODE XREF from fcn.004011e6 @ 0x401245(x)
│      ┌──> 0x00401202      668b7dfc       mov di, word [var_4h]
│      ╎│   0x00401206      3bd0           cmp edx, eax
│      ╎│   0x00401208      8bf2           mov esi, edx
│      ╎│   0x0040120a      0f47f0         cmova esi, eax
│      ╎│   0x0040120d      2bd6           sub edx, esi
│      ╎│   ; CODE XREF from fcn.004011e6 @ 0x401220(x)
│     ┌───> 0x0040120f      0fb603         movzx eax, byte [ebx]
│     ╎╎│   0x00401212      6603f8         add di, ax
│     ╎╎│   0x00401215      66897dfc       mov word [var_4h], di
│     ╎╎│   0x00401219      034dfc         add ecx, dword [var_4h]
│     ╎╎│   0x0040121c      43             inc ebx
│     ╎╎│   0x0040121d      83ee01         sub esi, 1
│     └───< 0x00401220      75ed           jne 0x40120f
│      ╎│   0x00401222      0fb645fc       movzx eax, byte [var_4h]
│      ╎│   0x00401226      66c1ef08       shr di, 8
│      ╎│   0x0040122a      6603c7         add ax, di
│      ╎│   0x0040122d      0fb7c0         movzx eax, ax
│      ╎│   0x00401230      8945fc         mov dword [var_4h], eax
│      ╎│   0x00401233      0fb6c1         movzx eax, cl
│      ╎│   0x00401236      66c1e908       shr cx, 8
│      ╎│   0x0040123a      6603c1         add ax, cx
│      ╎│   0x0040123d      0fb7c8         movzx ecx, ax
│      ╎│   0x00401240      6a14           push 0x14                   ; 20
│      ╎│   0x00401242      58             pop eax
│      ╎│   0x00401243      85d2           test edx, edx
│      └──< 0x00401245      75bb           jne 0x401202
│       │   0x00401247      5f             pop edi
│       │   0x00401248      5e             pop esi
│       │   0x00401249      5b             pop ebx
│       │   ; CODE XREF from fcn.004011e6 @ 0x4011f7(x)
│       └─> 0x0040124a      0fb655fc       movzx edx, byte [var_4h]
│           0x0040124e      8bc1           mov eax, ecx
│           0x00401250      c1e108         shl ecx, 8
│           0x00401253      2500ff0000     and eax, 0xff00
│           0x00401258      03c1           add eax, ecx
│           0x0040125a      668b4dfc       mov cx, word [var_4h]
│           0x0040125e      66c1e908       shr cx, 8
│           0x00401262      6603d1         add dx, cx
│           0x00401265      660bc2         or ax, dx
│           0x00401268      8be5           mov esp, ebp
│           0x0040126a      5d             pop ebp
└           0x0040126b      c3             ret
[0x004011e6]> agf
[0x004011e6]>  # fcn.004011e6 (int32_t arg_8h, int32_t arg_ch);

               ┌─────────────────────────────────────────────────────┐
               │  0x4011e6                                           │
               │   ; CALL XREF from fcn.00401008 @ 0x401054(x)       │
               │ 134: fcn.004011e6 (int32_t arg_8h, int32_t arg_ch); │
               │ ; arg int32_t arg_8h @ ebp+0x8                      │
               │ ; arg int32_t arg_ch @ ebp+0xc                      │
               │ ; var int32_t var_4h @ ebp-0x4                      │
               │ push ebp                                            │
               │ mov ebp, esp                                        │
               │ push ecx                                            │
               │ mov edx, dword [arg_ch]                             │
               │ ; 255                                               │
               │ mov ecx, 0xff                                       │
               │ mov dword [var_4h], ecx                             │
               │ test edx, edx                                       │
               │ je 0x40124a                                         │
               └─────────────────────────────────────────────────────┘
                       f t
                       │ │
                       │ └──────────────────────────────┐
                  ┌────┘                                │
                  │                                     │
              ┌────────────────────────────┐            │
              │  0x4011f9                  │            │
              │ push ebx                   │            │
              │ mov ebx, dword [arg_8h]    │            │
              │ push esi                   │            │
              │ push edi                   │            │
              │ ; 20                       │            │
              │ push 0x14                  │            │
              │ pop eax                    │            │
              └────────────────────────────┘            │
                  v                                     │
                  │                                     │
            ┌─────┘                                     │
┌─────────────┐                                         │
│           │ │                                         │
│     ┌─────────────────────────────────────────────┐   │
│     │  0x401202                                   │   │
│     │ ; CODE XREF from fcn.004011e6 @ 0x401245(x) │   │
│     │ mov di, word [var_4h]                       │   │
│     │ cmp edx, eax                                │   │
│     │ mov esi, edx                                │   │
│     │ cmova esi, eax                              │   │
│     │ sub edx, esi                                │   │
│     └─────────────────────────────────────────────┘   │
│         v                                             │
│         │                                             │
│         └─────────────────────────────────────┐       │
│                                               │       │
│                                               │       │
│                                               │       │
│       ┌───────────────────────────────────────┘       │
│┌────────┐                                             │
││      │ │                                             │
││┌─────────────────────────────────────────────┐       │
│││  0x40120f                                   │       │
│││ ; CODE XREF from fcn.004011e6 @ 0x401220(x) │       │
│││ movzx eax, byte [ebx]                       │       │
│││ add di, ax                                  │       │
│││ mov word [var_4h], di                       │       │
│││ add ecx, dword [var_4h]                     │       │
│││ inc ebx                                     │       │
│││ sub esi, 1                                  │       │
│││ jne 0x40120f                                │       │
││└─────────────────────────────────────────────┘       │
││        f t                                           │
││        │ │                                           │
│└──────────┘                                           │
│         └───┐                                         │
│             │                                         │
│         ┌─────────────────────────────┐               │
│         │  0x401222                   │               │
│         │ movzx eax, byte [var_4h]    │               │
│         │ shr di, 8                   │               │
│         │ add ax, di                  │               │
│         │ movzx eax, ax               │               │
│         │ mov dword [var_4h], eax     │               │
│         │ movzx eax, cl               │               │
│         │ shr cx, 8                   │               │
│         │ add ax, cx                  │               │
│         │ movzx ecx, ax               │               │
│         │ ; 20                        │               │
│         │ push 0x14                   │               │
│         │ pop eax                     │               │
│         │ test edx, edx               │               │
│         │ jne 0x401202                │               │
│         └─────────────────────────────┘               │
│               t f                                     │
│               │ │                                     │
└───────────────┘ │                                     │
                  │                                     │
                  │                                     │
              ┌────────────────────┐                    │
              │  0x401247          │                    │
              │ pop edi            │                    │
              │ pop esi            │                    │
              │ pop ebx            │                    │
              └────────────────────┘                    │
                  v                                     │
                  │                                     │
                  └────┐                                │
                       │ ┌──────────────────────────────┘
                       │ │
                 ┌─────────────────────────────────────────────┐
                 │  0x40124a                                   │
                 │ ; CODE XREF from fcn.004011e6 @ 0x4011f7(x) │
                 │ movzx edx, byte [var_4h]                    │
                 │ mov eax, ecx                                │
                 │ shl ecx, 8                                  │
                 │ and eax, 0xff00                             │
                 │ add eax, ecx                                │
                 │ mov cx, word [var_4h]                       │
                 │ shr cx, 8                                   │
                 │ add dx, cx                                  │
                 │ or ax, dx                                   │
                 │ mov esp, ebp                                │
                 │ pop ebp                                     │
                 │ ret                                         │
                 └─────────────────────────────────────────────┘
[0x004011e6]> s fcn.00401008
[0x00401008]> pdf
            ; CALL XREF from entry0 @ 0x401000(x)
┌ 281: fcn.00401008 ();
│           ; var SOCKET s @ ebp-0x4
│           ; var int32_t var_8h @ ebp-0x8
│           ; var int32_t var_ch @ ebp-0xc
│           0x00401008      55             push ebp
│           0x00401009      8bec           mov ebp, esp
│           0x0040100b      83ec0c         sub esp, 0xc
│           0x0040100e      53             push ebx
│           0x0040100f      56             push esi
│           0x00401010      57             push edi
│           0x00401011      8d45f8         lea eax, [var_8h]
│           0x00401014      50             push eax                    ; char *buf
│           0x00401015      e807010000     call fcn.00401121
│           0x0040101a      59             pop ecx
│           0x0040101b      8945fc         mov dword [s], eax
│           0x0040101e      837dfc00       cmp dword [s], 0
│       ┌─< 0x00401022      7505           jne 0x401029
│      ┌──< 0x00401024      e9ef000000     jmp 0x401118
│      ││   ; CODE XREF from fcn.00401008 @ 0x401022(x)
│      │└─> 0x00401029      b97c104000     mov ecx, 0x40107c           ; '|\x10@'
│      │    0x0040102e      83c179         add ecx, 0x79               ; 121
│      │    0x00401031      b87c104000     mov eax, 0x40107c           ; '|\x10@'
│      │    0x00401036      8a55f8         mov dl, byte [var_8h]
│      │    ; CODE XREF from fcn.00401008 @ 0x401045(x)
│      │┌─> 0x00401039      8a18           mov bl, byte [eax]
│      │╎   0x0040103b      32da           xor bl, dl
│      │╎   0x0040103d      80c322         add bl, 0x22                ; 34
│      │╎   0x00401040      8818           mov byte [eax], bl
│      │╎   0x00401042      40             inc eax
│      │╎   0x00401043      3bc1           cmp eax, ecx
│      │└─< 0x00401045      7cf2           jl 0x401039
│      │    0x00401047      b87c104000     mov eax, 0x40107c           ; '|\x10@'
│      │    0x0040104c      8945f4         mov dword [var_ch], eax
│      │    0x0040104f      6a79           push 0x79                   ; 'y' ; 121 ; int32_t arg_ch
│      │    0x00401051      ff75f4         push dword [var_ch]         ; int32_t arg_8h
│      │    0x00401054      e88d010000     call fcn.004011e6
│      │    0x00401059      59             pop ecx
│      │    0x0040105a      59             pop ecx
│      │    0x0040105b      0fb7c0         movzx eax, ax
│      │    0x0040105e      3d5efb0000     cmp eax, 0xfb5e
│      │┌─< 0x00401063      7417           je 0x40107c
│      ││   0x00401065      6a00           push 0
│      ││   0x00401067      6a14           push 0x14                   ; 20
│      ││   0x00401069      6830204000     push str.Nope__thats_not_it. ; 0x402030 ; "Nope, that's not it."
│      ││   0x0040106e      ff75fc         push dword [s]              ; SOCKET s
│      ││   0x00401071      ff151c204000   call dword [sym.imp.WS2_32.dll_send] ; 0x40201c ; int send(SOCKET s, const char *buf, int len, int flags)
│     ┌───< 0x00401077      e98b000000     jmp 0x401107
│     │││   ; CODE XREFS from fcn.00401008 @ 0x401029(r), 0x401031(r), 0x401047(r), 0x401063(x)
│     ││└─> 0x0040107c      33e1           xor esp, ecx
│     ││    0x0040107e      c49911068116   les ebx, [ecx + 0x16810611]
│     ││    0x00401084      f0329fc491..   lock xor bl, byte [edi + 0x61791c4]
│     ││    0x0040108b      8114f00681..   adc dword [eax + esi*8], 0xf1158106
│     ││    0x00401092      c4911a06811b   les edx, [ecx + 0x1b81061a]
│     ││┌─< 0x00401098      e206           loop 0x4010a0
│     │││   0x0040109a      8118f2068119   sbb dword [eax], 0x198106f2
│     │││   ; CODE XREF from fcn.00401008 @ 0x401098(x)
│     ││└─> 0x004010a0      f1             int1
│     ││    0x004010a1      06             push es
│     ││    0x004010a2      811ef0c4991f   sbb dword [esi], 0x1f99c4f0
│     ││    0x004010a8      c4911c06811d   les edx, [ecx + 0x1d81061c]
│     ││    0x004010ae      e606           out 6, al
│     ││    0x004010b0      8162ef0681..   and dword [edx - 0x11], 0xf2638106
│     ││    0x004010b7      06             push es
│     ││    0x004010b8      8160e3c499..   and dword [eax - 0x1d], 0x66199c4
│     ││    0x004010bf      8166bc0681..   and dword [esi - 0x44], 0xe6678106
│     ││    0x004010c6      06             push es
│     ││    0x004010c7      8164e80681..   and dword [eax + ebp*8 + 6], 0x69d6581 ; [0x69d6581:4]=-1
│     ││    0x004010cf      816af2c499..   sub dword [edx - 0xe], 0x66b99c4
│     ││    0x004010d6      8168a90681..   sub dword [eax - 0x57], 0xef698106
│     ││    0x004010dd      06             push es
│     ││    0x004010de      816eee0681..   sub dword [esi - 0x12], 0xae6f8106
│     ││    0x004010e5      06             push es
│     ││    0x004010e6      816ce30681..   sub dword [ebx + 6], 0x6ef6d81 ; [0x6ef6d81:4]=-1
│     ││    0x004010ee      8172e90681..   xor dword [edx - 0x17], 0x7c738106
│     ││    0x004010f5      6a00           push 0
│     ││    0x004010f7      6a2b           push 0x2b                   ; '+' ; 43
│     ││    0x004010f9      6848204000     push str.Congratulations__But_wait__wheres_my_flag_ ; 0x402048 ; "Congratulations! But wait, where's my flag?"
│     ││    0x004010fe      ff75fc         push dword [s]              ; SOCKET s
│     ││    0x00401101      ff151c204000   call dword [sym.imp.WS2_32.dll_send] ; 0x40201c ; int send(SOCKET s, const char *buf, int len, int flags)
│     ││    ; CODE XREF from fcn.00401008 @ 0x401077(x)
│     └───> 0x00401107      ff75fc         push dword [s]              ; SOCKET s
│      │    0x0040110a      ff1508204000   call dword [sym.imp.WS2_32.dll_closesocket] ; 0x402008 ; int closesocket(SOCKET s)
│      │    0x00401110      ff1528204000   call dword [sym.imp.WS2_32.dll_WSACleanup] ; 0x402028 ; "t" ; int WSACleanup(void)
│      │┌─< 0x00401116      eb02           jmp 0x40111a
│      ││   ; CODE XREF from fcn.00401008 @ 0x401024(x)
│      └──> 0x00401118      33c0           xor eax, eax
│       │   ; CODE XREF from fcn.00401008 @ 0x401116(x)
│       └─> 0x0040111a      5f             pop edi
│           0x0040111b      5e             pop esi
│           0x0040111c      5b             pop ebx
│           0x0040111d      8be5           mov esp, ebp
│           0x0040111f      5d             pop ebp
└           0x00401120      c3             ret
[0x00401008]> agf
[0x00401008]>  # fcn.00401008 ();

                         ┌─────────────────────────────────────────┐
                         │  0x401008                               │
                         │   ; CALL XREF from entry0 @ 0x401000(x) │
                         │ 281: fcn.00401008 ();                   │
                         │ ; var SOCKET s @ ebp-0x4                │
                         │ ; var int32_t var_8h @ ebp-0x8          │
                         │ ; var int32_t var_ch @ ebp-0xc          │
                         │ push ebp                                │
                         │ mov ebp, esp                            │
                         │ sub esp, 0xc                            │
                         │ push ebx                                │
                         │ push esi                                │
                         │ push edi                                │
                         │ lea eax, [var_8h]                       │
                         │ ; char *buf                             │
                         │ push eax                                │
                         │ call fcn.00401121;[oa]                  │
                         │ pop ecx                                 │
                         │ mov dword [s], eax                      │
                         │ cmp dword [s], 0                        │
                         │ jne 0x401029                            │
                         └─────────────────────────────────────────┘
                                 f t
                                 │ │
                                 │ └──────────┐
                    ┌────────────┘            │
                    │                         │
                ┌────────────────────┐    ┌─────────────────────────────────────────────┐
                │  0x401024          │    │  0x401029                                   │
                │ jmp 0x401118       │    │ ; CODE XREF from fcn.00401008 @ 0x401022(x) │
                └────────────────────┘    │ ; '|\x10@'                                  │
                    v                     │ mov ecx, 0x40107c                           │
                    │                     │ ; 121                                       │
                    │                     │ add ecx, 0x79                               │
                    │                     │ ; '|\x10@'                                  │
                    │                     │ mov eax, 0x40107c                           │
                    │                     │ mov dl, byte [var_8h]                       │
                    │                     └─────────────────────────────────────────────┘
                    │                         v
                    │                         │
    ┌───────────────┘                         │
    │                                         └────────┐
    │                                                  │
┌─────────────────────────────────────────────┐        │
│  0x401118                                   │        │
│ ; CODE XREF from fcn.00401008 @ 0x401024(x) │        │
│ xor eax, eax                                │        │
└─────────────────────────────────────────────┘        │
    v                                                  │
    │                                                  │
    └───────────────────────┐                          │
                            │                          └────┐
                           ┌──────────────────────────────────┐
                           ││                               │ │
                           ││                         ┌─────────────────────────────────────────────┐
                           ││                         │  0x401039                                   │
                           ││                         │ ; CODE XREF from fcn.00401008 @ 0x401045(x) │
                           ││                         │ mov bl, byte [eax]                          │
                           ││                         │ xor bl, dl                                  │
                           ││                         │ ; 34                                        │
                           ││                         │ add bl, 0x22                                │
                           ││                         │ mov byte [eax], bl                          │
                           ││                         │ inc eax                                     │
                           ││                         │ cmp eax, ecx                                │
                           ││                         │ jl 0x401039                                 │
                           ││                         └─────────────────────────────────────────────┘
                           ││                                 f t
                           ││                                 │ │
                           └────────────────────────────────────┘
                            │                                 └──────────────────────────┐
                            │                                                            │
                            │                                                        ┌────────────────────────────┐
                            │                                                        │  0x401047                  │
                            │                                                        │ ; '|\x10@'                 │
                            │                                                        │ mov eax, 0x40107c          │
                            │                                                        │ mov dword [var_ch], eax    │
                            │                                                        │ ; int32_t arg_ch           │
                            │                                                        │ ; 'y'                      │
                            │                                                        │ ; 121                      │
                            │                                                        │ push 0x79                  │
                            │                                                        │ ; int32_t arg_8h           │
                            │                                                        │ push dword [var_ch]        │
                            │                                                        │ call fcn.004011e6;[ob]     │
                            │                                                        │ pop ecx                    │
                            │                                                        │ pop ecx                    │
                            │                                                        │ movzx eax, ax              │
                            │                                                        │ cmp eax, 0xfb5e            │
                            │                                                        │ je 0x40107c                │
                            │                                                        └────────────────────────────┘
                            │                                                                f t
                            │                                                                │ │
                            │                                                                │ └────┐
                            │       ┌────────────────────────────────────────────────────────┘      │
                            │       │                                                               │
                            │   ┌───────────────────────────────────────────────────────────┐   ┌─────────────────────────────────────────────────────────────────────────────────────┐
                            │   │  0x401065                                                 │   │  0x40107c                                                                           │
                            │   │ push 0                                                    │   │ ; CODE XREFS from fcn.00401008 @ 0x401029(r), 0x401031(r), 0x401047(r), 0x401063(x) │
                            │   │ ; 20                                                      │   │ xor esp, ecx                                                                        │
                            │   │ push 0x14                                                 │   │ les ebx, [ecx + 0x16810611]                                                         │
                            │   │ ; 0x402030                                                │   │ lock xor bl, byte [edi + 0x61791c4]                                                 │
                            │   │ ; "Nope, that's not it."                                  │   │ adc dword [eax + esi*8], 0xf1158106                                                 │
                            │   │ push str.Nope__thats_not_it.                              │   │ les edx, [ecx + 0x1b81061a]                                                         │
                            │   │ ; SOCKET s                                                │   │ loop 0x4010a0                                                                       │
                            │   │ push dword [s]                                            │   └─────────────────────────────────────────────────────────────────────────────────────┘
                            │   │ ; 0x40201c                                                │         t f
                            │   │ ; int send(SOCKET s, const char *buf, int len, int flags) │         │ │
                            │   │ call dword [sym.imp.WS2_32.dll_send];[oc]                 │         │ │
                            │   │ jmp 0x401107                                              │         │ │
                            │   └───────────────────────────────────────────────────────────┘         │ │
                            │       v                                                                 │ │
                            │       │                                                                 │ │
                            │   ┌───┘                                                                 │ │
                            │   │                                         ┌───────────────────────────┘ │
                            │   │       ┌───────────────────────────────────────────────────────────────┘
                            │   │       │                                 │
                            │   │   ┌────────────────────────────────┐    │
                            │   │   │  0x40109a                      │    │
                            │   │   │ sbb dword [eax], 0x198106f2    │    │
                            │   │   └────────────────────────────────┘    │
                            │   │       v                                 │
                            │   │       │                                 │
                            │   │       └─┐ ┌─────────────────────────────┘
                            │   │         │ │
                            │   │   ┌───────────────────────────────────────────────────────────┐
                            │   │   │  0x4010a0                                                 │
                            │   │   │ ; CODE XREF from fcn.00401008 @ 0x401098(x)               │
                            │   │   │ int1                                                      │
                            │   │   │ push es                                                   │
                            │   │   │ sbb dword [esi], 0x1f99c4f0                               │
                            │   │   │ les edx, [ecx + 0x1d81061c]                               │
                            │   │   │ out 6, al                                                 │
                            │   │   │ and dword [edx - 0x11], 0xf2638106                        │
                            │   │   │ push es                                                   │
                            │   │   │ and dword [eax - 0x1d], 0x66199c4                         │
                            │   │   │ and dword [esi - 0x44], 0xe6678106                        │
                            │   │   │ push es                                                   │
                            │   │   │ ; [0x69d6581:4]=-1                                        │
                            │   │   │ and dword [eax + ebp*8 + 6], 0x69d6581                    │
                            │   │   │ sub dword [edx - 0xe], 0x66b99c4                          │
                            │   │   │ sub dword [eax - 0x57], 0xef698106                        │
                            │   │   │ push es                                                   │
                            │   │   │ sub dword [esi - 0x12], 0xae6f8106                        │
                            │   │   │ push es                                                   │
                            │   │   │ ; [0x6ef6d81:4]=-1                                        │
                            │   │   │ sub dword [ebx + 6], 0x6ef6d81                            │
                            │   │   │ xor dword [edx - 0x17], 0x7c738106                        │
                            │   │   │ push 0                                                    │
                            │   │   │ ; '+'                                                     │
                            │   │   │ ; 43                                                      │
                            │   │   │ push 0x2b                                                 │
                            │   │   │ ; 0x402048                                                │
                            │   │   │ ; "Congratulations! But wait, where's my flag?"           │
                            │   │   │ push str.Congratulations__But_wait__wheres_my_flag_       │
                            │   │   │ ; SOCKET s                                                │
                            │   │   │ push dword [s]                                            │
                            │   │   │ ; 0x40201c                                                │
                            │   │   │ ; int send(SOCKET s, const char *buf, int len, int flags) │
                            │   │   │ call dword [sym.imp.WS2_32.dll_send];[oc]                 │
                            │   │   └───────────────────────────────────────────────────────────┘
                            │   │       v
                            │   │       │
                            │   │     ┌─┘
                            │   └───────┐
                            │         │ │
                            │   ┌──────────────────────────────────────────────────┐
                            │   │  0x401107                                        │
                            │   │ ; SOCKET s                                       │
                            │   │ ; CODE XREF from fcn.00401008 @ 0x401077(x)      │
                            │   │ push dword [s]                                   │
                            │   │ ; 0x402008                                       │
                            │   │ ; int closesocket(SOCKET s)                      │
                            │   │ call dword [sym.imp.WS2_32.dll_closesocket];[od] │
                            │   │ ; 0x402028                                       │
                            │   │ ; "t"                                            │
                            │   │ ; int WSACleanup(void)                           │
                            │   │ call dword [sym.imp.WS2_32.dll_WSACleanup];[oe]  │
                            │   │ jmp 0x40111a                                     │
                            │   └──────────────────────────────────────────────────┘
                            │       v
                            │       │
                          ┌─│───────┘
                          │ │
                          │ │
                    ┌─────────────────────────────────────────────┐
                    │  0x40111a                                   │
                    │ ; CODE XREF from fcn.00401008 @ 0x401116(x) │
                    │ pop edi                                     │
                    │ pop esi                                     │
                    │ pop ebx                                     │
                    │ mov esp, ebp                                │
                    │ pop ebp                                     │
                    │ ret                                         │
                    └─────────────────────────────────────────────┘
[0x00401008]>
```

```c
int __usercall sub_401008@<eax>(int _EDI@<edi>, _DWORD *a2@<esi>)
{
  ...
  v16 = sub_401121(&v15);
  if ( !v16 )
    return 0;
  v2 = &loc_40107C;
  v3 = v15;
  do
  {
    *v2 = (v3 ^ *v2) + 34;
    ++v2;
  }
  ...
}
```

Okay so we can see instructions to decrypt other instructions, the key come from the opened and listening socket:

```
0x004011b4      6a00           push 0
0x004011b6      6a04           push 4                      ; 4 ; int len
0x004011b8      ff7508         push dword [buf]            ; char *buf
0x004011bb      57             push edi                    ; SOCKET s
0x004011bc      ff1518204000   call dword [sym.imp.WS2_32.dll_recv] ; 0x402018 ; int recv(SOCKET s, char *buf, int len, int flags)
```

```
0x00401029      b97c104000     mov ecx, 0x40107c           ; '|\x10@'
0x0040102e      83c179         add ecx, 0x79
0x00401031      b87c104000     mov eax, 0x40107c           ; '|\x10@'
0x00401036      8a55f8         mov dl, byte [var_8h]
```

```
0x00401039      8a18           mov bl, byte [eax]
0x0040103b      32da           xor bl, dl
0x0040103d      80c322         add bl, 0x22                ; 34
0x00401040      8818           mov byte [eax], bl
0x00401042      40             inc eax
0x00401043      3bc1           cmp eax, ecx
0x00401045      7cf2           jl 0x401039
```

This loop use only first byte of the key to `xor` instructions byte and add `0x22` to the result to get the real instructions, there is `0x79` encrypted bytes.