"""Generated from Smithy shape ``com.amazonaws.amplifygen3#SourceUploadSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.source_upload_summary

SourceUploadSummaryList: TypeAlias = list[
    "capo_amplifygen3.types.source_upload_summary.SourceUploadSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SourceUploadSummaryList:
    import capo_amplifygen3.types.source_upload_summary

    out: SourceUploadSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifygen3.types.source_upload_summary._deserialize_json(item))
    return out
