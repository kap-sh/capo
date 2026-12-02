"""Generated from Smithy shape ``com.amazonaws.assurance#AcceptInvitationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.invitation_status


class AcceptInvitationOutput(TypedDict, closed=True):
    status: "capo_assurance.types.invitation_status.InvitationStatus"
    """<p>The lifecycle state of the invitation. ACTIVE when the connection is live.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AcceptInvitationOutput) -> dict:
    out: dict = {}
    import capo_assurance.types.invitation_status

    out["status"] = capo_assurance.types.invitation_status.serialize_cbor(
        value["status"]
    )
    return out


def deserialize_cbor(data: dict) -> AcceptInvitationOutput:
    out: AcceptInvitationOutput = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_assurance.types.invitation_status

        out["status"] = capo_assurance.types.invitation_status.deserialize_cbor(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_assurance.types.invitation_status.InvitationStatus", ""
        )
    return out
