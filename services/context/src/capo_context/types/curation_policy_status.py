"""Generated from Smithy shape ``com.amazonaws.context#CurationPolicyStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>A curation policy's status.</p>"""
CurationPolicyStatus: TypeAlias = Literal[
    "DRAFT",
    "ACTIVE",
    "DELETED",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CurationPolicyStatus) -> str:
    return value


def deserialize_cbor(data: str) -> CurationPolicyStatus:
    return cast(CurationPolicyStatus, data)
