"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#ConnectionInvitationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_account.types.connection_invitation_summary

ConnectionInvitationSummaryList: TypeAlias = list[
    "capo_partnercentral_account.types.connection_invitation_summary.ConnectionInvitationSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ConnectionInvitationSummaryList:
    import capo_partnercentral_account.types.connection_invitation_summary

    out: ConnectionInvitationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_account.types.connection_invitation_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
