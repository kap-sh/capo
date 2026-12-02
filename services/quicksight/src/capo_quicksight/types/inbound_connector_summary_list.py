"""Generated from Smithy shape ``com.amazonaws.quicksight#InboundConnectorSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.inbound_connector_summary

InboundConnectorSummaryList: TypeAlias = list[
    "capo_quicksight.types.inbound_connector_summary.InboundConnectorSummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: InboundConnectorSummaryList) -> list:
    import capo_quicksight.types.inbound_connector_summary

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.inbound_connector_summary.serialize_json(item))
    return out


def deserialize_json(data: list) -> InboundConnectorSummaryList:
    import capo_quicksight.types.inbound_connector_summary

    out: InboundConnectorSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.inbound_connector_summary.deserialize_json(item)
        )
    return out
