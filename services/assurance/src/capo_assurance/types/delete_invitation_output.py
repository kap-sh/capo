"""Generated from Smithy shape ``com.amazonaws.assurance#DeleteInvitationOutput``."""

from typing_extensions import TypedDict


class DeleteInvitationOutput(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteInvitationOutput) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> DeleteInvitationOutput:
    out: DeleteInvitationOutput = {}  # type: ignore[typeddict-item]
    return out
