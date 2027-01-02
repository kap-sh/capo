"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#__listOfConnectorSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kafkaconnect.types.connector_summary

__listOfConnectorSummary: TypeAlias = list[
    "capo_kafkaconnect.types.connector_summary.ConnectorSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfConnectorSummary:
    import capo_kafkaconnect.types.connector_summary

    out: __listOfConnectorSummary = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kafkaconnect.types.connector_summary._deserialize_json(item))
    return out
