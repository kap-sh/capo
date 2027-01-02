"""Generated from Smithy shape ``com.amazonaws.quicksight#InboundConnectorSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.inbound_connector_summary

InboundConnectorSummaryList: TypeAlias = list[
    "capo_quicksight.types.inbound_connector_summary.InboundConnectorSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InboundConnectorSummaryList:
    import capo_quicksight.types.inbound_connector_summary

    out: InboundConnectorSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.inbound_connector_summary._deserialize_json(item)
        )
    return out
