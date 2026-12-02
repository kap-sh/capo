"""Generated from Smithy shape ``com.amazonaws.context#AgentContextStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>An agent context's lifecycle status.</p>"""
AgentContextStatus: TypeAlias = Literal[
    "CREATING",
    "ACTIVE",
    "UPDATING",
    "DELETING",
    "FAILED",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgentContextStatus) -> str:
    return value


def deserialize_cbor(data: str) -> AgentContextStatus:
    return cast(AgentContextStatus, data)
