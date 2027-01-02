"""Generated from Smithy shape ``com.amazonaws.connect#AssociatedContactSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.associated_contact_summary

AssociatedContactSummaryList: TypeAlias = list[
    "capo_connect.types.associated_contact_summary.AssociatedContactSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssociatedContactSummaryList:
    import capo_connect.types.associated_contact_summary

    out: AssociatedContactSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.associated_contact_summary._deserialize_json(item)
        )
    return out
