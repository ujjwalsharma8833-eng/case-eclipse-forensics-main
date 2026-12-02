#!/bin/bash
# Anti-forensic cleanup script (recovered from unallocated cluster 0x04A0)
shred -vzn 3 /home/thorne/eclipse_staging/*
touch -d '2023-01-15 08:00:00' /home/thorne/Documents/exfiltrated_docs.zip
rm -rf ~/.bash_history && history -c
