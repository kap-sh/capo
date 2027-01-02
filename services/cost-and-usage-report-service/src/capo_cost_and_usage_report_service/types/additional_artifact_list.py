"""Generated from Smithy shape ``com.amazonaws.costandusagereportservice#AdditionalArtifactList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_and_usage_report_service.types.additional_artifact

AdditionalArtifactList: TypeAlias = list[
    "capo_cost_and_usage_report_service.types.additional_artifact.AdditionalArtifact"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AdditionalArtifactList) -> list:
    import capo_cost_and_usage_report_service.types.additional_artifact

    out: list = []
    for item in value:
        out.append(
            capo_cost_and_usage_report_service.types.additional_artifact._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> AdditionalArtifactList:
    import capo_cost_and_usage_report_service.types.additional_artifact

    out: AdditionalArtifactList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_and_usage_report_service.types.additional_artifact._deserialize_aws_json_1_1(
                item
            )
        )
    return out
