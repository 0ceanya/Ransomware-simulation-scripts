import os
import random
import math

def calculate_shannon_entropy(data):
    """Calculates the Shannon entropy of a byte array or string."""
    if not data:
        return 0
    entropy = 0
    # If data is a string, encode it to bytes
    if isinstance(data, str):
        data = data.encode('utf-8')
        
    for x in range(256):
        p_x = float(data.count(x)) / len(data)
        if p_x > 0:
            entropy += - p_x * math.log2(p_x)
    return entropy

def main():
    target_dir = r"C:\DummyData"
    os.makedirs(target_dir, exist_ok=True)

    # Expanded vocabulary to increase randomness and entropy naturally
    vocab = [
    "financial", "report", "quarterly", "earnings", "revenue", "loss", "margin", 
    "taxes", "audit", "compliance", "stakeholder", "meeting", "agenda", "summary", 
    "executive", "budget", "forecast", "analysis", "corporate", "strategy", 
    "investment", "portfolio", "assets", "liabilities", "equity", "dividend",
    "market", "share", "growth", "metrics", "performance", "indicator", "objective",
    "contract", "appendix", "confidential", "amendment", "liability", "protocol",
    "standard", "procedure", "validation", "synergy", "leverage", "optimization",
    "infrastructure", "scalability", "deployment", "integration", "pipeline",
    "sprint", "agile", "backlog", "milestone", "deliverable", "roadmap",
    "final", "draft", "revised", "update", "backup", "archive", "deprecated",
    "the", "and", "to", "of", "a", "in", "is", "that", "for", "on", "with", "as", 
    "by", "we", "our", "this", "will", "are", "be", "from", "at", "an", "have",
    "which", "not", "but", "or", "if", "then", "than", "about", "into", "over"
    ]

    print(f"[*] Generating 500 legitimate files in {target_dir}...")
    
    for i in range(500):
        file_path = os.path.join(target_dir, f"financial_report_{i}.txt")
        
        # Randomize document length
        doc_length = random.randint(1000, 3000)
        document_words = random.choices(vocab, k=doc_length)
        
        content = " ".join(document_words)
        
        # Inject random numbers for realism
        for _ in range(random.randint(20, 100)): 
            content = content.replace(" ", f" {random.randint(100, 99999)} ", 1)
            
        with open(file_path, "w", encoding='utf-8') as f:
            f.write(content)
            
        # Calculate and log entropy
        with open(file_path, "rb") as f:
            file_bytes = f.read()
            entropy = calculate_shannon_entropy(file_bytes)
            
        # Print log for assignment documentation
        print(f"[+] Created: {os.path.basename(file_path)} | Size: {len(file_bytes)} bytes | Entropy: {entropy:.2f}")

    print("[*] Dummy data generation complete. Ready for baseline testing.")

if __name__ == "__main__":
    main()