"""Generated from Smithy shape ``com.amazonaws.gameliftstreams#ApplicationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_gameliftstreams.types.application_summary

ApplicationSummaryList: TypeAlias = list[
    "capo_gameliftstreams.types.application_summary.ApplicationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ApplicationSummaryList:
    import capo_gameliftstreams.types.application_summary

    out: ApplicationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_gameliftstreams.types.application_summary._deserialize_json(item)
        )
    return out
