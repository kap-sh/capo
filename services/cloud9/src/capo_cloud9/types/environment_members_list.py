"""Generated from Smithy shape ``com.amazonaws.cloud9#EnvironmentMembersList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloud9.types.environment_member

EnvironmentMembersList: TypeAlias = list[
    "capo_cloud9.types.environment_member.EnvironmentMember"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EnvironmentMembersList:
    import capo_cloud9.types.environment_member

    out: EnvironmentMembersList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloud9.types.environment_member._deserialize_aws_json_1_1(item))
    return out
