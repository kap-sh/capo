"""Generated from Smithy shape ``com.amazonaws.context#PrincipalType``."""

from typing import Literal, TypeAlias

"""<p>The kind of principal a <code>PrincipalId</code> names.</p>"""
PrincipalType: TypeAlias = Literal[
    "USER",
    "GROUP",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PrincipalType) -> str:
    return value
