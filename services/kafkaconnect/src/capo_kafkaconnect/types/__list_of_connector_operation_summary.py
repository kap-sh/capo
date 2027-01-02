"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#__listOfConnectorOperationSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kafkaconnect.types.connector_operation_summary

__listOfConnectorOperationSummary: TypeAlias = list[
    "capo_kafkaconnect.types.connector_operation_summary.ConnectorOperationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfConnectorOperationSummary:
    import capo_kafkaconnect.types.connector_operation_summary

    out: __listOfConnectorOperationSummary = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kafkaconnect.types.connector_operation_summary._deserialize_json(item)
        )
    return out
