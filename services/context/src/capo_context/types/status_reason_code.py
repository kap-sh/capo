"""Generated from Smithy shape ``com.amazonaws.context#StatusReasonCode``."""

from typing import Literal, TypeAlias, cast

"""<p>Why the service put a proposal or change set in its current status.</p>"""
StatusReasonCode: TypeAlias = Literal[
    "REQUEST_EXPIRED",
    "CONNECTION_REMOVED",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: StatusReasonCode) -> str:
    return value


def deserialize_cbor(data: str) -> StatusReasonCode:
    return cast(StatusReasonCode, data)
