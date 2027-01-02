"""Generated from Smithy shape ``com.amazonaws.securityhub#ConnectorSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.connector_summary

ConnectorSummaryList: TypeAlias = list[
    "capo_securityhub.types.connector_summary.ConnectorSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConnectorSummaryList:
    import capo_securityhub.types.connector_summary

    out: ConnectorSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.connector_summary._deserialize_json(item))
    return out
