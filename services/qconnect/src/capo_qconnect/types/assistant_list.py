"""Generated from Smithy shape ``com.amazonaws.qconnect#AssistantList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.assistant_summary

AssistantList: TypeAlias = list[
    "capo_qconnect.types.assistant_summary.AssistantSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> AssistantList:
    import capo_qconnect.types.assistant_summary

    out: AssistantList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qconnect.types.assistant_summary.deserialize_json(item))
    return out
