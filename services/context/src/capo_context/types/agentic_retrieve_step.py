"""Generated from Smithy shape ``com.amazonaws.context#AgenticRetrieveStep``."""

from typing import Literal, TypeAlias, cast

AgenticRetrieveStep: TypeAlias = Literal[
    "Planning",
    "Retrieval",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticRetrieveStep) -> str:
    return value


def deserialize_cbor(data: str) -> AgenticRetrieveStep:
    return cast(AgenticRetrieveStep, data)
