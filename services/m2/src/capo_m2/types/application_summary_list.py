"""Generated from Smithy shape ``com.amazonaws.m2#ApplicationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_m2.types.application_summary

ApplicationSummaryList: TypeAlias = list[
    "capo_m2.types.application_summary.ApplicationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ApplicationSummaryList:
    import capo_m2.types.application_summary

    out: ApplicationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_m2.types.application_summary._deserialize_json(item))
    return out
