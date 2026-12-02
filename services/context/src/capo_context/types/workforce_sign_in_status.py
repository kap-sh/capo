"""Generated from Smithy shape ``com.amazonaws.context#WorkforceSignInStatus``."""

from typing import Literal, TypeAlias, cast

WorkforceSignInStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: WorkforceSignInStatus) -> str:
    return value


def deserialize_cbor(data: str) -> WorkforceSignInStatus:
    return cast(WorkforceSignInStatus, data)
