"""Generated from Smithy shape ``com.amazonaws.assurance#InvitationStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The current lifecycle state of the invitation.</p>"""
InvitationStatus: TypeAlias = Literal[
    "PENDING",
    "ACTIVE",
    "REJECTED",
    "REVOKED",
    "EXPIRED",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: InvitationStatus) -> str:
    return value


def _deserialize_cbor(data: str) -> InvitationStatus:
    return cast(InvitationStatus, data)
