"""Generated from Smithy shape ``com.amazonaws.context#AccessEffect``."""

from typing import Literal, TypeAlias

"""<p>Specifies whether access is allowed or denied.</p>"""
AccessEffect: TypeAlias = Literal[
    "ALLOW",
    "DENY",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AccessEffect) -> str:
    return value
