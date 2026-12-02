"""Generated from Smithy shape ``com.amazonaws.assurance#RejectInvitationOutput``."""

from typing_extensions import TypedDict


class RejectInvitationOutput(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: RejectInvitationOutput) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> RejectInvitationOutput:
    out: RejectInvitationOutput = {}  # type: ignore[typeddict-item]
    return out
