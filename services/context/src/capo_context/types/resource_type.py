"""Generated from Smithy shape ``com.amazonaws.context#ResourceType``."""

from typing import Literal, TypeAlias, cast

ResourceType: TypeAlias = Literal[
    "agent-context",
    "connection",
    "curation-policy",
    "evaluation",
    "ontology",
    "ontology-induction",
    "resource-policy",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ResourceType) -> str:
    return value


def deserialize_cbor(data: str) -> ResourceType:
    return cast(ResourceType, data)
