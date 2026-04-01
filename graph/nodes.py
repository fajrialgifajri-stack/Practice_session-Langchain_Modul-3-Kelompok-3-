from typing import Literal
from langchain_openai import ChatOpenAI
from graph.state import State
from data.products import PRODUCTS
from data.promos import PROMOS

# Satu instance LLM dipakai oleh semua node
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.7,
)


# ─── Node 1: filter_agent ────────────────────────────────────────────────────
def filter_agent(state: State) -> dict:
    """
    Mengklasifikasikan intent pertanyaan user.

    Alur:
      Input  → state["messages"][0] = pertanyaan asli user
      Proses → LLM mengklasifikasi ke salah satu kategori
      Output → {"messages": [AIMessage(content="product"|"promo"|"other")]}
    """
    question = state["messages"][0]   # pertanyaan asli user
    history  = state["history"]

    prompt = f"""Kamu adalah agent klasifikasi. Tugasmu adalah mengklasifikasikan pertanyaan pelanggan
menjadi TEPAT SATU dari tiga kategori berikut: [product, promo, other].

Aturan:
- Jawab HANYA dengan kata: product, promo, atau other
- Tanpa tanda baca, spasi tambahan, huruf kapital, atau penjelasan apapun

Contoh:
- 'Berapa harga jaket?' -> product
- 'Ada diskon hari ini?' -> promo
- 'Toko buka jam berapa?' -> other
- 'Rekomendasikan outfit untuk kantor' -> product
- 'Apakah ada promo weekend?' -> promo

chat history: {history}
question: {question}"""

    response = llm.invoke(prompt)
    return {"messages": [response]}


# ─── Routing Function (Conditional Edge) ─────────────────────────────────────
def classify_flow(state: State) -> Literal["product_agent", "promo_agent", "basic_agent"]:
    """
    Membaca output filter_agent dan menentukan node berikutnya.

    Alur:
      Input  → state["messages"][-1].content = output dari filter_agent
      Proses → cek string, tentukan routing
      Output → string nama node berikutnya
    """
    classification = state["messages"][-1].content.strip().lower()
    print(f"   [routing] intent terdeteksi: '{classification}'")

    if classification == "product":
        return "product_agent"
    elif classification == "promo":
        return "promo_agent"
    else:
        return "basic_agent"


# ─── Node 2: product_agent ───────────────────────────────────────────────────
def product_agent(state: State) -> dict:
    """
    Menjawab pertanyaan seputar produk toko.

    PENTING: Ambil messages[0] — pertanyaan ASLI user,
    bukan messages[-1] yang berisi output 'product' dari filter_agent.
    """
    question = state["messages"][0]   # ← pertanyaan asli, BUKAN hasil filter
    history  = state["history"]

    prompt = f"""Kamu adalah chatbot yang membantu pelanggan dalam percakapan tentang produk fashion
dari "Toko Pakaian Purwadhika". Jawab pertanyaan dengan ramah, sopan, dan persuasif dalam menawarkan
barang kepada pelanggan. Gunakan chat history untuk menangkap konteks percakapan.

{PRODUCTS}

chat history: {history}
question: {question}"""

    response = llm.invoke(prompt)
    return {"messages": [response]}


# ─── Node 3: promo_agent ─────────────────────────────────────────────────────
def promo_agent(state: State) -> dict:
    """
    Menjawab pertanyaan seputar promo toko.

    PENTING: Ambil messages[0] — pertanyaan ASLI user.
    """
    question = state["messages"][0]
    history  = state["history"]

    prompt = f"""Kamu adalah chatbot yang membantu pelanggan dalam percakapan tentang promo
yang ditawarkan oleh "Toko Pakaian Purwadhika". Jawab dengan ramah dan sopan.
Gunakan chat history untuk menangkap konteks percakapan.

{PROMOS}

chat history: {history}
question: {question}"""

    response = llm.invoke(prompt)
    return {"messages": [response]}


# ─── Node 4: basic_agent ─────────────────────────────────────────────────────
def basic_agent(state: State) -> dict:
    """
    Menjawab pertanyaan umum yang tidak masuk kategori produk atau promo.

    PENTING: Ambil messages[0] — pertanyaan ASLI user.
    """
    question = state["messages"][0]
    history  = state["history"]

    prompt = f"""Kamu adalah chatbot "Toko Pakaian Purwadhika" yang akan membantu menjawab
pertanyaan pelanggan. Jawab pertanyaan dengan ramah dan sopan.
Gunakan chat history untuk menangkap konteks percakapan.

Info toko:
- Jam operasional: Senin–Sabtu 09.00–21.00, Minggu 10.00–20.00
- Lokasi: Jl. Purwadhika No. 1, Jakarta Selatan
- Kontak: 0800-PURWA (bebas pulsa)
- Website: www.tokopakaianpurwadhika.id
- Member card: gratis, bisa daftar di kasir atau website

chat history: {history}
question: {question}"""

    response = llm.invoke(prompt)
    return {"messages": [response]}
