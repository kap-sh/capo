"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#EngagementInvitationPayloadType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of payload that an engagement invitation carries. Valid values are <code>OpportunityInvitation</code>, <code>LeadInvitation</code>, and <code>AccountPlanningInvitation</code>.</p>"""
EngagementInvitationPayloadType: TypeAlias = Literal[
    "OpportunityInvitation",
    "LeadInvitation",
    "AccountPlanningInvitation",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: EngagementInvitationPayloadType) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> EngagementInvitationPayloadType:
    return cast(EngagementInvitationPayloadType, data)
