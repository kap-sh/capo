"""Generated from Smithy shape ``com.amazonaws.assurance#ChatAuthor``."""

from typing import Literal, TypeAlias, cast

"""<p>The author of a chat message.</p>"""
ChatAuthor: TypeAlias = Literal[
    "user",
    "agent",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ChatAuthor) -> str:
    return value


def deserialize_cbor(data: str) -> ChatAuthor:
    return cast(ChatAuthor, data)
