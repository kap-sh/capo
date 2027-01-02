"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#ConnectorSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_observabilityadmin.types.connector_summary

ConnectorSummaries: TypeAlias = list[
    "capo_observabilityadmin.types.connector_summary.ConnectorSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConnectorSummaries:
    import capo_observabilityadmin.types.connector_summary

    out: ConnectorSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_observabilityadmin.types.connector_summary._deserialize_json(item)
        )
    return out
