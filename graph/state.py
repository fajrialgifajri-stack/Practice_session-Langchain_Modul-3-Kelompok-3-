from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph.message import add_messages


class State(TypedDict):
    # add_messages = operator append (bukan replace)
    # Setiap node yang return {"messages": [...]} akan di-append, bukan menimpa
    messages: Annotated[list, add_messages]

    # Chat history untuk konteks multi-turn
    # Format: [{"role": "user", "content": "..."}, {"role": "assistant", "content": "..."}]
    history: list
