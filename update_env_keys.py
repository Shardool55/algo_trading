"""
Helper script to update .env file with correct API keys
"""
import os
import re

# Your working API keys
NEW_API_KEY = "PKUI35B7NEO7QL2QNS66NJUVNI"
NEW_SECRET_KEY = "4tt7qC1o71y1pveAyyGr8pjEfv3mwBhvc4baAVEu4MuE"

def update_env_file():
    """Update .env file with new API keys"""
    env_path = ".env"
    
    if not os.path.exists(env_path):
        print(f"[ERROR] {env_path} file not found!")
        print("Creating new .env file...")
        content = f"""ALPACA_API_KEY_ID={NEW_API_KEY}
ALPACA_API_SECRET_KEY={NEW_SECRET_KEY}
ALPACA_PAPER_BASE=https://paper-api.alpaca.markets
ALPACA_DATA_BASE=https://data.alpaca.markets
GROQ_API_KEY=your_groq_key
"""
        with open(env_path, 'w') as f:
            f.write(content)
        print(f"[SUCCESS] Created {env_path} with new API keys")
        return
    
    # Read existing .env file
    with open(env_path, 'r') as f:
        content = f.read()
    
    # Update API keys
    old_content = content
    
    # Replace API_KEY_ID
    content = re.sub(
        r'ALPACA_API_KEY_ID=.*',
        f'ALPACA_API_KEY_ID={NEW_API_KEY}',
        content
    )
    
    # Replace SECRET_KEY
    content = re.sub(
        r'ALPACA_API_SECRET_KEY=.*',
        f'ALPACA_API_SECRET_KEY={NEW_SECRET_KEY}',
        content
    )
    
    if content != old_content:
        # Write updated content
        with open(env_path, 'w') as f:
            f.write(content)
        print(f"[SUCCESS] Updated {env_path} with new API keys")
        print("\nUpdated keys:")
        print(f"  ALPACA_API_KEY_ID={NEW_API_KEY}")
        print(f"  ALPACA_API_SECRET_KEY={'*' * 20}...{NEW_SECRET_KEY[-4:]}")
    else:
        print(f"[INFO] {env_path} already has the correct keys (or keys not found)")

if __name__ == "__main__":
    print("=" * 60)
    print("Updating .env file with correct API keys")
    print("=" * 60)
    update_env_file()
    print("\n" + "=" * 60)
    print("Next step: Run 'python diagnose_alpaca.py' to verify")
    print("=" * 60)

