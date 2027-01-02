"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#EngagementInvitationsPayloadType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.engagement_invitation_payload_type

EngagementInvitationsPayloadType: TypeAlias = list[
    "capo_partnercentral_selling.types.engagement_invitation_payload_type.EngagementInvitationPayloadType"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: EngagementInvitationsPayloadType) -> list:
    import capo_partnercentral_selling.types.engagement_invitation_payload_type

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_selling.types.engagement_invitation_payload_type._serialize_aws_json_1_0(
                item
            )
        )
    return out
