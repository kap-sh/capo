"""Generated from Smithy shape ``com.amazonaws.sesv2#SuppressedDestinationSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.suppressed_destination_summary

SuppressedDestinationSummaries: TypeAlias = list[
    "capo_sesv2.types.suppressed_destination_summary.SuppressedDestinationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SuppressedDestinationSummaries:
    import capo_sesv2.types.suppressed_destination_summary

    out: SuppressedDestinationSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sesv2.types.suppressed_destination_summary._deserialize_json(item)
        )
    return out
