import itertools

class UniversalHybridEngine:
    def __init__(self, key: str):
        if not key:
            raise ValueError("Key cannot be empty.")
        self.key = key
        self.key_bytes = [ord(c) for c in key]
        
        # Affine parameters derived from key (Multiplier 'a' must be odd to be coprime to 256)
        self.affine_a = (sum(self.key_bytes) * 2 + 1) % 256
        self.affine_b = sum(self.key_bytes) % 256
        self.affine_a_inv = self._mod_inverse(self.affine_a, 256)

    def _mod_inverse(self, a: int, m: int) -> int:
        for x in range(1, m):
            if (a * x) % m == 1:
                return x
        raise ValueError(f"Modular inverse does not exist for a={a}, m={m}")

    # --- 1. VIGENÈRE STEP (Byte Shift) ---
    def _vigenere(self, byte_array: list, decrypt: bool = False) -> list:
        result = []
        key_cycle = itertools.cycle(self.key_bytes)
        for b in byte_array:
            k = next(key_cycle)
            shift = -k if decrypt else k
            result.append((b + shift) % 256)
        return result

    # --- 2. AFFINE STEP (Byte Scaling) ---
    def _affine(self, byte_array: list, decrypt: bool = False) -> list:
        result = []
        for b in byte_array:
            if not decrypt:
                result.append((self.affine_a * b + self.affine_b) % 256)
            else:
                result.append((self.affine_a_inv * (b - self.affine_b)) % 256)
        return result

    # --- 3. COLUMNAR TRANSPOSITION STEP (Index Permutation) ---
    def _transposition(self, byte_array: list) -> list:
        key_order = sorted(range(len(self.key)), key=lambda k: self.key[k])
        columns = [[] for _ in range(len(self.key))]
        
        for i, b in enumerate(byte_array):
            columns[i % len(self.key)].append(b)
            
        result = []
        for col_idx in key_order:
            result.extend(columns[col_idx])
        return result

    def _detransposition(self, byte_array: list) -> list:
        key_order = sorted(range(len(self.key)), key=lambda k: self.key[k])
        num_cols = len(self.key)
        num_rows = len(byte_array) // num_cols
        remainder = len(byte_array) % num_cols
        
        col_lengths = [num_rows + (1 if i < remainder else 0) for i in range(num_cols)]
        cols = {}
        current_idx = 0
        for col_idx in key_order:
            cols[col_idx] = byte_array[current_idx:current_idx + col_lengths[col_idx]]
            current_idx += col_lengths[col_idx]
            
        result = [0] * len(byte_array)
        col_counters = [0] * num_cols
        
        for i in range(len(byte_array)):
            col_idx = i % num_cols
            result[i] = cols[col_idx][col_counters[col_idx]]
            col_counters[col_idx] += 1
            
        return result

    # --- 4. XOR OBFUSCATION STEP ---
    def _xor(self, byte_array: list) -> list:
        key_cycle = itertools.cycle(self.key_bytes)
        return [b ^ next(key_cycle) for b in byte_array]

    # --- PUBLIC INTERFACE ---
    def encrypt(self, plaintext: str) -> str:
        data = [ord(c) for c in plaintext]
        data = self._vigenere(data, decrypt=False)
        data = self._affine(data, decrypt=False)
        data = self._transposition(data)
        data = self._xor(data)
        return "".join(f"{b:02x}" for b in data)

    def decrypt(self, ciphertext_hex: str) -> str:
        data = [int(ciphertext_hex[i:i+2], 16) for i in range(0, len(ciphertext_hex), 2)]
        data = self._xor(data)
        data = self._detransposition(data)
        data = self._affine(data, decrypt=True)
        data = self._vigenere(data, decrypt=True)
        return "".join(chr(b) for b in data)