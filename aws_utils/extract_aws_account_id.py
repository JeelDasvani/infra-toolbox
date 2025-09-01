import base64


def extract_aws_account_id(access_key_id: str) -> str:
    """
    Extract AWS account ID from an access key ID.

    Args:
        access_key_id (str): The AWS access key ID.

    Returns:
        str: 12-digit AWS account ID.

    Raises:
        ValueError: If the access key ID prefix is unsupported.
    """
    # Validate prefix
    prefix = access_key_id[:4]
    if prefix[0] in ['I', 'J'] or not prefix.startswith('A'):
        raise ValueError("Unsupported or old-style AWS access key ID")

    # Remove prefix (first 4 characters)
    trimmed = access_key_id[4:]

    # Add padding for base32 decode
    padded = trimmed + '=' * ((8 - len(trimmed) % 8) % 8)

    # Decode using base32 (AWS uses base32 without padding, uppercase)
    decoded = base64.b32decode(padded)

    # Use first 6 bytes
    first6 = decoded[:6]
    num = int.from_bytes(first6, byteorder='big', signed=False)

    # Apply the correct mask and shift
    account = (num & 0x7FFFFFFFFF80) >> 7  # 47-bit mask, shift right 7 bits

    # Return as zero-padded 12-digit AWS account ID
    return f"{account:012d}"


#  Test Example
if __name__ == "__main__":
    keys = [
        "--------",  # Example placeholder
    ]

    for key in keys:
        try:
            print(key, "→", extract_aws_account_id(key))
        except Exception as e:
            print(key, "❌ error:", e)
