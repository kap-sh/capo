"""Generated from Smithy shape ``com.amazonaws.rekognition#ProjectPolicies``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.project_policy

ProjectPolicies: TypeAlias = list["capo_rekognition.types.project_policy.ProjectPolicy"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ProjectPolicies:
    import capo_rekognition.types.project_policy

    out: ProjectPolicies = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_rekognition.types.project_policy._deserialize_aws_json_1_1(item)
        )
    return out
