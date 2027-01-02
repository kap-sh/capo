"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#AccessPreviewsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_accessanalyzer.types.access_preview_summary

AccessPreviewsList: TypeAlias = list[
    "capo_accessanalyzer.types.access_preview_summary.AccessPreviewSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AccessPreviewsList:
    import capo_accessanalyzer.types.access_preview_summary

    out: AccessPreviewsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_accessanalyzer.types.access_preview_summary._deserialize_json(item)
        )
    return out
