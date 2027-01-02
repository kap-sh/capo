"""Generated from Smithy shape ``com.amazonaws.qbusiness#RelevantContentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.relevant_content

RelevantContentList: TypeAlias = list[
    "capo_qbusiness.types.relevant_content.RelevantContent"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RelevantContentList:
    import capo_qbusiness.types.relevant_content

    out: RelevantContentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qbusiness.types.relevant_content._deserialize_json(item))
    return out
