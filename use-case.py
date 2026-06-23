from engine import UniversalHybridEngine

def run_production_example():
    # 1. Setup our secret system key passphrase
    SYSTEM_SECRET = "P@$$w0rd_Str0ng_2026!"
    
    # Initialize the engine
    crypto_engine = UniversalHybridEngine(key=SYSTEM_SECRET)
    
    # 2. Complex real-world raw string containing alphanumeric, symbols, JSON formatting
    raw_payload = (
        "DB_CONN='postgresql://admin:Secret_Pass123@localhost:5432/live_db'; "
        "SESSION_TIMEOUT=3600; API_KEY='sk_live_#99@xyz!!';"
    )
    
    print("=================== CRYPTO ENGINE ACTIVE ===================")
    print(f"Original Raw Payload:\n{raw_payload}\n")
    
    # 3. Execute Encryption
    hex_ciphertext = crypto_engine.encrypt(raw_payload)
    print(f"Encrypted Safe Output (Hex String):\n{hex_ciphertext}\n")
    
    # 4. Execute Decryption
    recovered_payload = crypto_engine.decrypt(hex_ciphertext)
    print(f"Decrypted Verification Output:\n{recovered_payload}\n")
    
    # 5. Integrity Check
    if raw_payload == recovered_payload:
        print("✅ SUCCESS: Data integrity verified. Every character, symbol, and digit perfectly preserved.")
    else:
        print("❌ ERROR: Integrity failure.")

if __name__ == "__main__":
    run_production_example()