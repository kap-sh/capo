"""Generated from Smithy shape ``com.amazonaws.configservice#ConnectorSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.connector_summary

ConnectorSummaries: TypeAlias = list[
    "capo_config_service.types.connector_summary.ConnectorSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ConnectorSummaries:
    import capo_config_service.types.connector_summary

    out: ConnectorSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.connector_summary._deserialize_aws_json_1_1(item)
        )
    return out
