import sqlite3
import hashlib

DATABASE_PATH = "data/spike_t.db"

AGENCIES = [
    # (username, name, password, email, role, agency)
    ("jkr_tggu", "Jabatan Kerja Raya Terengganu", "jkr123", "admin@jkr.terengganu.gov.my", "jabatan", "JKR"),
    ("jps_tggu", "Jabatan Pengairan & Saliran Terengganu", "jps123", "admin@water.terengganu.gov.my", "jabatan", "JPS"),
    ("motac_tggu", "Kementerian Pelancongan Terengganu", "motac123", "admin@motac.gov.my", "jabatan", "MOTAC"),
    ("pmint_tggu", "Perbadanan PMINT Terengganu", "pmint123", "admin@pmint.gov.my", "jabatan", "PMINT"),
    ("lkim_tggu", "LKIM Terengganu", "lkim123", "admin@lkim.gov.my", "jabatan", "LKIM"),
    ("infra_tggu", "Jabatan Infrastruktur & Utiliti", "infra123", "admin@infra.terengganu.gov.my", "jabatan", "INFRA"),
    ("pelancongan_tggu", "Tourism Terengganu", "tour123", "admin@tourism.terengganu.gov.my", "jabatan", "PELANCONGAN"),
    ("pertanian_tggu", "Jabatan Pertanian Terengganu", "tanian123", "admin@doa.gov.my", "jabatan", "PERTANIAN"),
    ("kebajikan_tggu", "JKM Terengganu", "jkm123", "admin@jkm.gov.my", "jabatan", "KEBAJIKAN"),
    ("sukan_tggu", "Majlis Sukan Terengganu", "sukan123", "admin@sukan.terengganu.gov.my", "jabatan", "SUKAN"),
]

conn = sqlite3.connect(DATABASE_PATH)
cursor = conn.cursor()

for agency in AGENCIES:
    try:
        cursor.execute("""
            INSERT INTO users (username, name, password, email, role, agency)
            VALUES (?, ?, ?, ?, ?, ?)
        """, agency)
        print(f"✅ Added: {agency[1]}")
    except sqlite3.IntegrityError:
        print(f"⚠️ Already exists: {agency[1]}")

conn.commit()
conn.close()

print("\n" + "="*50)
print("SEMUA PENGGUNA AGENSI BERJAYA DITAMBAH!")
print("="*50)