"""Generated from Smithy shape ``com.amazonaws.context#WorkforceSignInStatus``."""

from typing import Literal, TypeAlias, cast

WorkforceSignInStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: WorkforceSignInStatus) -> str:
    return value


def _deserialize_cbor(data: str) -> WorkforceSignInStatus:
    return cast(WorkforceSignInStatus, data)
