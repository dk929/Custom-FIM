File Integrity Monitoring System

What is FIM?

FIM is a security control that helps detect unauthorized changes in files and directories.

It’s critical for detecting malware, insider threats, and attacks such as ransomware or privilege escalation.

It’s widely used in industries under compliance rules like PCI-DSS, HIPAA, and ISO 27001.

2. How does it work?

Files are scanned at baseline → their cryptographic hashes (like SHA256) are stored.

At regular intervals, files are rescanned → new hashes are compared to the original.

If hashes differ → the file has been modified → alert is generated.



