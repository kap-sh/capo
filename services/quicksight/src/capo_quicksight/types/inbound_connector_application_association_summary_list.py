"""Generated from Smithy shape ``com.amazonaws.quicksight#InboundConnectorApplicationAssociationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.inbound_connector_application_association_summary

InboundConnectorApplicationAssociationSummaryList: TypeAlias = list[
    "capo_quicksight.types.inbound_connector_application_association_summary.InboundConnectorApplicationAssociationSummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: InboundConnectorApplicationAssociationSummaryList) -> list:
    import capo_quicksight.types.inbound_connector_application_association_summary

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.inbound_connector_application_association_summary.serialize_json(
                item
            )
        )
    return out


def deserialize_json(data: list) -> InboundConnectorApplicationAssociationSummaryList:
    import capo_quicksight.types.inbound_connector_application_association_summary

    out: InboundConnectorApplicationAssociationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.inbound_connector_application_association_summary.deserialize_json(
                item
            )
        )
    return out
