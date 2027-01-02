"""Generated from Smithy shape ``com.amazonaws.ssm#CloudConnectorSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.cloud_connector_summary

CloudConnectorSummaryList: TypeAlias = list[
    "capo_ssm.types.cloud_connector_summary.CloudConnectorSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CloudConnectorSummaryList:
    import capo_ssm.types.cloud_connector_summary

    out: CloudConnectorSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm.types.cloud_connector_summary._deserialize_aws_json_1_1(item)
        )
    return out
