# Ransomware-simulation-scripts

# COS30015 IT Security: Ransomware Simulation & Defense (T1486)

**⚠️ ACADEMIC SIMULATION ONLY:** This repository contains no live or real malware. These custom scripts were developed solely for an academic air-gapped lab environment to simulate cryptographic behaviors and evaluate reactive defensive heuristics. 

## Overview
This repository contains the custom source code developed for an active simulation mapping to MITRE ATT&CK **T1486** (Data Encrypted for Impact) and **T1059.001** (Command and Scripting Interpreter: PowerShell). It demonstrates both the offensive execution and the defensive Endpoint Detection and Response (EDR) utilizing Sysmon and Wazuh.

## Repository Contents

* **`T1486Sim.ps1` (The Attacker)**
    * A custom PowerShell script utilizing native `.NET` AES cryptography APIs (`System.Security.Cryptography.Aes`). It recursively encrypts text files in a target directory and deletes the originals to trigger modification logs.
* **`entropy_active_response.py` (The Defender)**
    * A custom Python script integrated with Wazuh's Active Response framework. It calculates the Shannon Entropy of newly created files upon receiving Sysmon Event ID 11 logs. If entropy exceeds 7.5 and lacks a safe "Magic Byte" signature, it terminates the offending process.
* **`generate_dummy_data.py` (The Baseline)**
    * A Python utility script that generates 500 legitimate text files with randomized vocabulary to establish a mathematically accurate baseline entropy (typically 4.2 - 4.4).
* **`sysmonconfig.xml` (The Telemetry)**
    * A targeted Sysmon configuration designed to strictly monitor and forward Event ID 11 (FileCreate) and Event ID 1 (ProcessCreate) to the Wazuh Agent.

## Environment
These scripts are designed to be executed in a strictly isolated, Host-Only virtual network utilizing Windows 11 and Ubuntu Linux 24.04 VMs.
