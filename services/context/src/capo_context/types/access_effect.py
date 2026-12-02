"""Generated from Smithy shape ``com.amazonaws.context#AccessEffect``."""

from typing import Literal, TypeAlias, cast

"""<p>Specifies whether access is allowed or denied.</p>"""
AccessEffect: TypeAlias = Literal[
    "ALLOW",
    "DENY",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AccessEffect) -> str:
    return value


def deserialize_cbor(data: str) -> AccessEffect:
    return cast(AccessEffect, data)
