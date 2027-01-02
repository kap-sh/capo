"""Generated from Smithy shape ``com.amazonaws.assurance#PrincipalType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of principal that the permission set is assigned to.</p>"""
PrincipalType: TypeAlias = Literal[
    "USER",
    "GROUP",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PrincipalType) -> str:
    return value


def _deserialize_cbor(data: str) -> PrincipalType:
    return cast(PrincipalType, data)
