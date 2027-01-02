"""Generated from Smithy shape ``com.amazonaws.assurance#InboundInvitationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.inbound_invitation_summary

InboundInvitationSummaryList: TypeAlias = list[
    "capo_assurance.types.inbound_invitation_summary.InboundInvitationSummary"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> InboundInvitationSummaryList:
    import capo_assurance.types.inbound_invitation_summary

    out: InboundInvitationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_assurance.types.inbound_invitation_summary._deserialize_cbor(item)
        )
    return out
