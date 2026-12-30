"""Generated from Smithy shape ``com.amazonaws.connect#IntegrationAssociationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.integration_association_summary

IntegrationAssociationSummaryList: TypeAlias = list[
    "capo_connect.types.integration_association_summary.IntegrationAssociationSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> IntegrationAssociationSummaryList:
    import capo_connect.types.integration_association_summary

    out: IntegrationAssociationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.integration_association_summary.deserialize_json(item)
        )
    return out
