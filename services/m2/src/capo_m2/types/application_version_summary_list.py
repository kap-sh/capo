"""Generated from Smithy shape ``com.amazonaws.m2#ApplicationVersionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_m2.types.application_version_summary

ApplicationVersionSummaryList: TypeAlias = list[
    "capo_m2.types.application_version_summary.ApplicationVersionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ApplicationVersionSummaryList:
    import capo_m2.types.application_version_summary

    out: ApplicationVersionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_m2.types.application_version_summary._deserialize_json(item))
    return out
