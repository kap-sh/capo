"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#UseCaseSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.use_case_summary_entry

UseCaseSummaryList: TypeAlias = list[
    "capo_marketplace_discovery.types.use_case_summary_entry.UseCaseSummaryEntry"
]


# --- restJson1 ser/de ---
def serialize_json(value: UseCaseSummaryList) -> list:
    import capo_marketplace_discovery.types.use_case_summary_entry

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_discovery.types.use_case_summary_entry.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> UseCaseSummaryList:
    import capo_marketplace_discovery.types.use_case_summary_entry

    out: UseCaseSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.use_case_summary_entry.deserialize_json(
                item
            )
        )
    return out
