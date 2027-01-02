"""Generated from Smithy shape ``com.amazonaws.rekognition#ProjectDescriptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.project_description

ProjectDescriptions: TypeAlias = list[
    "capo_rekognition.types.project_description.ProjectDescription"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ProjectDescriptions:
    import capo_rekognition.types.project_description

    out: ProjectDescriptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_rekognition.types.project_description._deserialize_aws_json_1_1(item)
        )
    return out
