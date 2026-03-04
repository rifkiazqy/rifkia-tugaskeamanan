# Implementasi RSA From Scratch (Python)

Deskripsi
Repository ini berisi implementasi algoritma RSA (Rivest–Shamir–Adleman) yang dibuat dari awal (from scratch) menggunakan bahasa Python tanpa menggunakan library kriptografi seperti `import rsa` atau `cryptography`.

Program ini dibuat untuk memenuhi tugas mata kuliah Kriptografi dengan metode pengumpulan Opsi 2 (Implementasi Kode).

## 👨‍🎓 Identitas Mahasiswa
Nama  : Rifkia Zaqli Yaumulalam  
NIM   : 25051204325  
Algoritma : RSA (Kriptografi Asimetris)

---

Tentang RSA
RSA adalah algoritma kriptografi asimetris yang menggunakan dua kunci:
- Public Key (untuk enkripsi)
- Private Key (untuk dekripsi)
Keamanan RSA bergantung pada kesulitan faktorisasi bilangan prima besar.

Tahapan Algoritma RSA
1️⃣ Key Generation
- Memilih dua bilangan prima (p dan q)
- Menghitung n = p × q
- Menghitung φ(n) = (p − 1)(q − 1)
- Memilih e yang relatif prima terhadap φ(n)
- Menghitung d sebagai modular inverse dari e terhadap φ(n)
Public Key  = (e, n)  
Private Key = (d, n)

2️⃣ Enkripsi
Rumus:
C = M^e mod n
Setiap karakter plaintext diubah ke ASCII lalu dienkripsi.

3️⃣ Dekripsi
Rumus:
M = C^d mod n
Ciphertext dikembalikan ke plaintext menggunakan private key.

▶️ Cara Menjalankan Program
1. Install Python terlebih dahulu
2. Download atau clone repository ini
3. Buka terminal pada folder project
4. Jalankan perintah:
