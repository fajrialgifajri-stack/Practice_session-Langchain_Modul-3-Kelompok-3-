# Smart Clothing Store Chatbot — Pendekatan A (LangGraph Multi-Node)

Chatbot toko pakaian yang dibangun dengan **LangGraph** menggunakan arsitektur multi-node.
Setiap pertanyaan user diklasifikasikan terlebih dahulu oleh `filter_agent`,
lalu diteruskan ke node spesialis yang sesuai.

---

## Arsitektur

```
START → filter_agent → (classify_flow) → product_agent ┐
                                        → promo_agent   ├→ END
                                        → basic_agent  ┘
```

### Komponen utama

| Komponen | File | Fungsi |
|---|---|---|
| `State` | `graph/state.py` | TypedDict dengan `messages` (add_messages) dan `history` |
| `filter_agent` | `graph/nodes.py` | Mengklasifikasi intent → `product` / `promo` / `other` |
| `classify_flow` | `graph/nodes.py` | Routing function — menentukan node berikutnya |
| `product_agent` | `graph/nodes.py` | Menjawab pertanyaan tentang produk |
| `promo_agent` | `graph/nodes.py` | Menjawab pertanyaan tentang promo |
| `basic_agent` | `graph/nodes.py` | Menjawab pertanyaan umum |
| Graph assembly | `graph/workflow.py` | Merakit dan compile semua node |

---

## Cara Install & Run

### 1. Clone / download project ini

```bash
cd clothing-bot-a
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set API Key

Salin file `.env` dan isi dengan API key OpenAI kamu:

```bash
cp .env .env.local
# edit .env — ganti 'your-api-key-here' dengan key asli
```

Atau set langsung di terminal:

```bash
export OPENAI_API_KEY=sk-...
```

### 4. Jalankan chatbot

```bash
python main.py
```

---

## Contoh Output

```
============================================================
🛍️  Selamat datang di Toko Pakaian Purwadhika!
   Ketik 'quit' / 'exit' / 'q' untuk keluar.
============================================================

Anda: Produk apa saja yang dijual?
   [routing] intent terdeteksi: 'product'

🤖 Bot: Halo! Terima kasih sudah mampir ke Toko Pakaian Purwadhika! 😊
Kami menjual berbagai produk fashion berkualitas:
1. Celana Panjang Pria — Rp299.000
2. Pakaian Wanita — Rp189.000
...

Anda: Ada promo hari ini?
   [routing] intent terdeteksi: 'promo'

🤖 Bot: Wah, kebetulan! Kalau hari ini Jumat, ada TGIF Sale diskon 30% ...

Anda: Toko buka sampai jam berapa?
   [routing] intent terdeteksi: 'other'

🤖 Bot: Toko kami buka Senin–Sabtu pukul 09.00–21.00 ...
```

---

## Struktur Folder

```
clothing-bot-a/
├── main.py              # Entry point, CLI loop
├── requirements.txt
├── .env                 # API key (jangan di-commit ke git)
├── graph/
│   ├── __init__.py
│   ├── state.py         # TypedDict State definition
│   ├── nodes.py         # Semua node + routing function
│   └── workflow.py      # StateGraph assembly + compile
└── data/
    ├── __init__.py
    ├── products.py      # Data produk
    └── promos.py        # Data promo
```

---

## Catatan Penting

- **`messages[0]` bukan `messages[-1]`** — di `product_agent`, `promo_agent`, dan `basic_agent`,
  selalu ambil `messages[0]` (pertanyaan asli user). `messages[-1]` berisi output filter_agent
  yaitu string `"product"` / `"promo"` / `"other"`.

- **`add_messages`** — operator ini membuat setiap return `{"messages": [...]}` di-append
  ke list, bukan menimpa. Tanpa ini, riwayat pesan akan hilang setiap giliran.

- **Prompt filter_agent harus eksplisit** — instruksikan LLM untuk hanya menjawab satu kata
  tanpa tanda baca agar `classify_flow` bisa match dengan benar.
