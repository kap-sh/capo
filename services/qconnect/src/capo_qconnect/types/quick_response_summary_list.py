"""Generated from Smithy shape ``com.amazonaws.qconnect#QuickResponseSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.quick_response_summary

QuickResponseSummaryList: TypeAlias = list[
    "capo_qconnect.types.quick_response_summary.QuickResponseSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> QuickResponseSummaryList:
    import capo_qconnect.types.quick_response_summary

    out: QuickResponseSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qconnect.types.quick_response_summary._deserialize_json(item))
    return out


def _redact_sensitive(value: QuickResponseSummaryList) -> list[Any]:
    import capo_qconnect.types.quick_response_summary

    return [
        capo_qconnect.types.quick_response_summary._redact_sensitive(item)
        for item in value
    ]
