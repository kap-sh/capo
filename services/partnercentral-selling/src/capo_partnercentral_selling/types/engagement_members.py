"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#EngagementMembers``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.engagement_member

EngagementMembers: TypeAlias = list[
    "capo_partnercentral_selling.types.engagement_member.EngagementMember"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> EngagementMembers:
    import capo_partnercentral_selling.types.engagement_member

    out: EngagementMembers = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_selling.types.engagement_member._deserialize_aws_json_1_0(
                item
            )
        )
    return out


def _redact_sensitive(value: EngagementMembers) -> list[Any]:
    import capo_partnercentral_selling.types.engagement_member

    return [
        capo_partnercentral_selling.types.engagement_member._redact_sensitive(item)
        for item in value
    ]
