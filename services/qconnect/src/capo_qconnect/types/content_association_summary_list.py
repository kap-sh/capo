"""Generated from Smithy shape ``com.amazonaws.qconnect#ContentAssociationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.content_association_summary

ContentAssociationSummaryList: TypeAlias = list[
    "capo_qconnect.types.content_association_summary.ContentAssociationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ContentAssociationSummaryList:
    import capo_qconnect.types.content_association_summary

    out: ContentAssociationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_qconnect.types.content_association_summary._deserialize_json(item)
        )
    return out
