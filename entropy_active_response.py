import sys
import json
import math
import subprocess

def calculate_shannon_entropy(data):
    if not data:
        return 0
    entropy = 0
    for x in range(256):
        p_x = float(data.count(x)) / len(data)
        if p_x > 0:
            entropy += - p_x * math.log2(p_x)
    return entropy

def is_known_compressed_format(file_bytes):
    """Checks file headers (magic bytes) for common high-entropy file types."""
    if len(file_bytes) < 4:
        return False
        
    # Dictionary of known Magic Bytes (Signatures)
    signatures = {
        b'\x50\x4B\x03\x04': "ZIP/DOCX/XLSX",
        b'\x25\x50\x44\x46': "PDF",
        b'\x1F\x8B\x08': "GZIP",
        b'\x89\x50\x4E\x47': "PNG",
        b'\xFF\xD8\xFF': "JPEG"
    }
    
    for sig, filetype in signatures.items():
        if file_bytes.startswith(sig):
            return True
            
    return False

def main():
        # Wazuh passes the path to the alerts.json payload as the first argument
    try:
        input_data = sys.stdin.readline()
        if not input_data:
            sys.exit(0)
        alert = json.loads(input_data)
    except Exception:
        sys.exit(0) # Exit cleanly if Wazuh didn't pass valid JSON

    try:
        # Extract the target file and the Process ID from the Sysmon Event 11 log
        target_file = alert['parameters']['alert']['data']['win']['eventdata']['targetFilename']
        process_id = alert['parameters']['alert']['data']['win']['eventdata']['processId']
        
        # Read the newly created file in binary mode
        with open(target_file, 'rb') as f:
            file_bytes = f.read()
            
        # Calculate Entropy
        entropy_score = calculate_shannon_entropy(file_bytes)
        
        # Threat Logic: Check entropy AND ensure it's not a known safe compressed file
        if entropy_score > 7.5:
            if not is_known_compressed_format(file_bytes):
                # High entropy + Unknown signature = Ransomware
                subprocess.call(['taskkill', '/F', '/PID', str(process_id)])
                
                with open(r"C:\Defender_Entropy_Log.txt", "a") as log:
                    log.write(f"ALERT: Killed PID {process_id}. File {target_file} had critical entropy ({entropy_score:.2f}) and unknown signature.\n")
            else:
                # High entropy but known signature = Normal User Activity (e.g., saving a ZIP)
                with open(r"C:\Defender_Entropy_Log.txt", "a") as log:
                    log.write(f"INFO: Ignored PID {process_id}. File {target_file} had high entropy ({entropy_score:.2f}) but matched a known safe signature.\n")
                
    except Exception as e:
        sys.exit(0)

if __name__ == "__main__":
    main()