import os
from dotenv import load_dotenv
from graph.workflow import graph_app

load_dotenv()


def run_chatbot():
    """
    CLI loop untuk multi-turn conversation dengan Pendekatan A (LangGraph).

    Alur per iterasi:
      1. Terima input dari user
      2. Invoke graph dengan messages (pertanyaan baru) + history (konteks lama)
      3. Ambil jawaban dari messages[-1].content
      4. Append user input + jawaban ke history
      5. Ulangi
    """
    print("=" * 60)
    print("🛍️  Selamat datang di Toko Pakaian Purwadhika!")
    print("   Ketik 'quit' / 'exit' / 'q' untuk keluar.")
    print("=" * 60)

    history = []  # menyimpan riwayat percakapan antar giliran

    while True:
        # ── Terima input ──────────────────────────────────────────
        try:
            user_input = input("\nAnda: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\nTerima kasih sudah berkunjung! Sampai jumpa! 👋")
            break

        if not user_input:
            continue

        if user_input.lower() in ["quit", "exit", "q"]:
            print("\nTerima kasih sudah berkunjung! Sampai jumpa! 👋")
            break

        # ── Invoke graph ──────────────────────────────────────────
        state = {
            "messages": [{"role": "user", "content": user_input}],
            "history": history,
        }

        try:
            result  = graph_app.invoke(state)
            answer  = result["messages"][-1].content
        except Exception as e:
            print(f"\n⚠️  Terjadi error: {e}")
            continue

        # ── Tampilkan jawaban ─────────────────────────────────────
        print(f"\n🤖 Bot: {answer}")

        # ── Update history untuk giliran berikutnya ───────────────
        history.append({"role": "user",      "content": user_input})
        history.append({"role": "assistant", "content": answer})


if __name__ == "__main__":
    run_chatbot()
