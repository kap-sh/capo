"""Generated from Smithy shape ``com.amazonaws.assurance#InvitationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.invitation_summary

InvitationSummaryList: TypeAlias = list[
    "capo_assurance.types.invitation_summary.InvitationSummary"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: InvitationSummaryList) -> list:
    import capo_assurance.types.invitation_summary

    out: list = []
    for item in value:
        out.append(capo_assurance.types.invitation_summary.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> InvitationSummaryList:
    import capo_assurance.types.invitation_summary

    out: InvitationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.invitation_summary.deserialize_cbor(item))
    return out
