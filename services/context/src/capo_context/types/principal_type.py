"""Generated from Smithy shape ``com.amazonaws.context#PrincipalType``."""

from typing import Literal, TypeAlias, cast

"""<p>The kind of principal a <code>PrincipalId</code> names.</p>"""
PrincipalType: TypeAlias = Literal[
    "USER",
    "GROUP",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: PrincipalType) -> str:
    return value


def deserialize_cbor(data: str) -> PrincipalType:
    return cast(PrincipalType, data)
