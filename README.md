markdown_content = """# Universal Hybrid Classical Cipher Engine (mod 256)

A robust, byte-level hybrid cryptographic engine implemented in Python. This project brings classical cryptographic design philosophies (Substitution, Permutation, and Obfuscation) into the modern era by scaling operations to the full 8-bit byte spectrum ($mod\\\\ 256$). 

Unlike traditional classical ciphers that are confined to the 26-letter English alphabet, this engine natively preserves and secures uppercase letters, lowercase letters, numbers, spaces, punctuation, and complex special characters (such as JSON or connection strings) without any data degradation or padding artifacts.

---

## ─── Architecture Overview ───

The architecture executes a strict four-stage sequential pipeline to maximize diffusion and confusion, making traditional cryptanalysis (like frequency mapping or $n$-gram tracking) completely ineffective.

[ Plaintext Input ]
│
▼
┌────────────────────────────────────────┐
│  1. Vigenère Cipher (Byte-Shift)       │
└────────────────────────────────────────┘
│
▼
┌────────────────────────────────────────┐
│  2. Affine Cipher (Byte-Scaling)       │
└────────────────────────────────────────┘
│
▼
┌────────────────────────────────────────┐
│  3. Columnar Transposition (Shuffle)   │
└────────────────────────────────────────┘
│
▼
┌────────────────────────────────────────┐
│  4. Bitwise XOR (Binary Obfuscation)   │
└────────────────────────────────────────┘
│
▼
[ Secure Hexadecimal Ciphertext ]

### Included Ciphers & Cryptographic Steps

1. **Vigenère Cipher (Polyalphabetic Byte-Shift):**
   The plaintext string is converted into its raw byte values ($0-255$). A key-cycling stream shifts each individual byte dynamically based on the byte values of the passphrase. This breaks single-character frequency tracking.
   $$\text{Encryption: } E(x) = (x + k) \pmod{256}$$

2. **Affine Cipher (Non-Linear Byte Scaling):**
   To shatter linear relationships across repeating bytes (such as whitespace or common characters like zeros), the byte array undergoes modular math multiplication. The multiplier $a$ is dynamically derived from the passphrase and structurally guaranteed to be odd (ensuring it is coprime to 256 so a mathematical modular inverse exists for flawless decryption).
   $$\text{Encryption: } E(x) = (a \cdot x + b) \pmod{256}$$

3. **Columnar Transposition (Permutation & Diffusion):**
   The scaled bytes are written into a matrix grid where the number of columns equals the passphrase length. The columns are then rearranged according to the alphabetical sorted index of the key characters, and read out sequentially. This completely shatters local context and structural distance between characters.

4. **Bitwise XOR Layer (Final Obfuscation):**
   The shuffled array passes through a final bitwise XOR gate against the key bytes, masking the algebraic signatures left behind by the modular steps and outputting raw binary blocks, formatted cleanly as a lowercase hexadecimal string.

---

## ─── Installation & Project Structure ───

Keep your project cleanly structured within your directory:

```bash
nix-cypher/
├── engine.py       # Core crypto class definition
└── use-case.py     # Application environment wrapper

No external dependencies are required. The project runs completely out of the box using Python 3.x native modules (itertools).
─── Use Case Explanation ───
Real-World Scenario

When working with development environments, microservices, or local automation scripts, you often need to store or pass sensitive internal configuration strings. Leaving these in plaintext inside scripts or environment logs exposes them to unauthorized reading.

Standard classical ciphers fail because they break when they encounter punctuation like :, /, or @. Modern standard libraries (like cryptography or PyCryptoDome) require heavy installation footprints.

This engine solves that specific gap by providing a zero-dependency, lightweight script that can take structured config properties—including connection URLs, JSON structures, numbers, and symbols—and convert them into a safe hexadecimal string that can be easily stored or passed between systems.

To run the pipeline and verify output correctness:
python use-case.py

─── Security Warning & Disclaimer ───

This project is an advanced custom implementation designed to showcase how classical cryptographic techniques scale when applied to byte arrays (mod 256). It should not replace certified, industry-standard modern primitives such as AES-GCM or ChaCha20 in production enterprise deployments requiring authenticated encryption and resistance against side-channel attack vectors.