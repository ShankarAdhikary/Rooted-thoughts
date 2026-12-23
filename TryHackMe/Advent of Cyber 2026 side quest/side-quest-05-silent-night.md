# Side Quest 5 - Silent Night

Created By: Shankar Adhikary (hacker_anna)

Guide for the room [SQ5: Silent Night](https://tryhackme.com/room/sq5-silent-night-h2rt6drm). The investigation combines a Windows memory image with a network capture. The program `DepotView.exe` reveals the domain queried by the victim, but the key needed to open the server's response is in the `VERSION.dll` DLL loaded by the program. The TLS traffic uses a weak RSA key, whose factors can be recovered with Fermat's method.

Use the AttackBox or a Kali machine connected to the TryHackMe VPN. Your own machine is convenient for keeping the files and the command history. The room's Windows VM provides the tools and the two original artifacts. The script [sq5_recover.py](scripts/sq5_recover.py) automates the reconstruction steps once you have extracted the process dump and copied the capture.

## 1. Obtain the artifacts from the VM

Start the Lab Machine and copy the IP address shown on the page. The RDP credentials appear in the room itself. Prepare a folder on Kali and connect, sharing this folder with the VM:

```bash
mkdir -p ~/sq5-silent-night
cd ~/sq5-silent-night
export TARGET='IP_DA_LAB_MACHINE'
xfreerdp /v:"$TARGET" /u:Administrator /cert:tofu \
  /drive:sq5,"$PWD"
```

On the VM, open PowerShell. The evidence files are in `C:\Users\Administrator\Desktop\artifacts`. Copy the capture to the shared folder:

```powershell
$evidence = 'C:\Users\Administrator\Desktop\artifacts'
Get-ChildItem -LiteralPath $evidence | Select-Object Name,Length
Copy-Item -LiteralPath "$evidence\capture.pcapng" `
    -Destination '\\tsclient\sq5\capture.pcapng'
```

The `memory.mem` dump is several gigabytes. You do not need to transfer it in full: use Volatility installed at `C:\Users\Administrator\Desktop\tools\volatility3-2.28.2` to extract only the memory of the relevant process.

## 2. Identify the program and the loaded DLL

On the VM, run:

```powershell
$vol = 'C:\Users\Administrator\Desktop\tools\volatility3-2.28.2\vol.py'
python $vol -f "$evidence\memory.mem" windows.pslist |
    Select-String 'DepotView.exe'
```

Note the PID of `DepotView.exe`. In the provided image, it was `8844`, but confirm the value in your result. The DLL list shows a `VERSION.dll` in the application's own directory, instead of the normal copy in `C:\Windows\System32`:

```powershell
$pidDepot = 8844  # replace with the PID found
python $vol -f "$evidence\memory.mem" windows.dlllist --pid $pidDepot |
    Select-String 'VERSION.dll|DepotView.exe'
```

Extract the address space of this process. Volatility writes `pid.<PID>.dmp` to the current directory. Then copy the file to Kali:

```powershell
Set-Location 'C:\Users\Administrator\Desktop\tools'
python $vol -f "$evidence\memory.mem" windows.memmap `
    --pid $pidDepot --dump
Copy-Item -LiteralPath "pid.$pidDepot.dmp" `
    -Destination "\\tsclient\sq5\pid.$pidDepot.dmp"
```

On Kali, confirm the two clues left in the dump. The process environment holds `DEPOT_SESSION`, and the DLL queries a version field called `DepotToken`:

```bash
strings -a -el "pid.$pidDepot.dmp" | grep 'DEPOT_SESSION='
strings -a -el "pid.$pidDepot.dmp" | grep 'DepotToken'
```

The script locates the PE image of `VERSION.dll` inside the dump. If you want to follow manually, look for the `MZ` signature before the UTF-16LE string `\StringFileInfo\040904b0\DepotToken`, confirm the `PE\0\0` signature at the offset indicated by the header, and open the reconstructed DLL in a disassembler. The `VerQueryValueW` function of this DLL looks for `DepotToken`. When the field does not exist, it reads `DEPOT_SESSION` and applies XOR to 23 bytes of `.rdata`, repeating the session bytes as the key. The result is the first part of the proof.

## 3. Locate and decrypt the TLS connection

On Kali, filter the SNI names in the capture:

```bash
tshark -r capture.pcapng -Y tls.handshake.extensions_server_name \
  -T fields -e ip.dst -e tls.handshake.extensions_server_name |
  grep 'silent-night.thm'
```

The domain also appears in a string inside the executable. The connection uses TLS 1.2 with `TLS_RSA_WITH_AES_128_GCM_SHA256`. Extract the server's certificate to examine its public key:

```bash
tshark -r capture.pcapng \
  -Y 'tls.handshake.type==11 && ip.addr==192.168.1.141' \
  -T fields -e tls.handshake.certificate | \
  xxd -r -p | openssl x509 -inform DER -noout -text
```

The certificate presents a 1024-bit RSA modulus whose prime factors are close to each other. For a modulus `n = p × q`, compute `a = ceil(sqrt(n))` and `b = sqrt(a² - n)`. When `b` is an integer, `p = a - b` and `q = a + b`. In this case, the first attempt already produces valid factors. With `e = 65537`, derive `d = e⁻¹ mod ((p-1)(q-1))` and rebuild the private key. This allows decrypting the pre-master secret of the `Client Key Exchange` message.

The ClientHello and ServerHello advertise TLS extension `23`, **Extended Master Secret**. Therefore, the master secret is `PRF(pre_master, "extended master secret", SHA256(handshake_messages), 48)`, where `handshake_messages` concatenates the handshake messages up to `Client Key Exchange`, without the TLS record headers. Generate a `CLIENT_RANDOM` line for the `SSLKEYLOGFILE` and ask Tshark to decrypt the HTTP stream. The script performs exactly these operations:

```bash
python3 -m pip install cryptography
python3 sq5_recover.py "pid.$pidDepot.dmp" capture.pcapng
```

Copy the [script](scripts/sq5_recover.py) to the working directory before running it. It looks for the certificate by the name `silent-night.thm`, factors the modulus, rebuilds the TLS secret, and reads the HTTP response. The key files are temporary and do not need to be copied to the repository.

## 4. Open the manifest and form the proof

After the TLS decryption, the request is `GET /manifest/latest`. The response is JSON with the fields `cipher`, `key`, `encoding`, and `sealed`. They indicate RC4, the key named `depot token`, and data encoded in hexadecimal. The `DepotToken` obtained in step 2 is the RC4 key: decode `sealed` from hex to bytes, apply RC4, and concatenate the resulting text to the first part. The script prints the reconstructed proof for you to enter in the room's single question.

Answer: `[REDACTED]`

## Helper files

- [sq5_recover.py](scripts/sq5_recover.py) - rebuilds the DLL from the dump, decrypts the TLS stream in the capture, and recovers the proof from the room's artifacts.

[Back to the Side Quests index](README.md)
