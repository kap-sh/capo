"""Generated from Smithy shape ``com.amazonaws.opensearch#ApplicationSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.application_summary

ApplicationSummaries: TypeAlias = list[
    "capo_opensearch.types.application_summary.ApplicationSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ApplicationSummaries:
    import capo_opensearch.types.application_summary

    out: ApplicationSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_opensearch.types.application_summary.deserialize_json(item))
    return out
