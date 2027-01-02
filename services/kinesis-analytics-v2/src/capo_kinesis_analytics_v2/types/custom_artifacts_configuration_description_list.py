"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#CustomArtifactsConfigurationDescriptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.custom_artifact_configuration_description

CustomArtifactsConfigurationDescriptionList: TypeAlias = list[
    "capo_kinesis_analytics_v2.types.custom_artifact_configuration_description.CustomArtifactConfigurationDescription"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: list,
) -> CustomArtifactsConfigurationDescriptionList:
    import capo_kinesis_analytics_v2.types.custom_artifact_configuration_description

    out: CustomArtifactsConfigurationDescriptionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kinesis_analytics_v2.types.custom_artifact_configuration_description._deserialize_aws_json_1_1(
                item
            )
        )
    return out
