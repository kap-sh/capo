"""Generated from Smithy shape ``com.amazonaws.ssmcontacts#EngagementsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_contacts.types.engagement

EngagementsList: TypeAlias = list["capo_ssm_contacts.types.engagement.Engagement"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EngagementsList:
    import capo_ssm_contacts.types.engagement

    out: EngagementsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm_contacts.types.engagement._deserialize_aws_json_1_1(item))
    return out
