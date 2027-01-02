"""Generated from Smithy shape ``com.amazonaws.qconnect#ContentSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.content_summary

ContentSummaryList: TypeAlias = list[
    "capo_qconnect.types.content_summary.ContentSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ContentSummaryList:
    import capo_qconnect.types.content_summary

    out: ContentSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qconnect.types.content_summary._deserialize_json(item))
    return out
