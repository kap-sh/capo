"""Generated from Smithy shape ``com.amazonaws.connect#ViewsSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.view_summary

ViewsSummaryList: TypeAlias = list["capo_connect.types.view_summary.ViewSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ViewsSummaryList:
    import capo_connect.types.view_summary

    out: ViewsSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.view_summary._deserialize_json(item))
    return out


def _redact_sensitive(value: ViewsSummaryList) -> list[Any]:
    import capo_connect.types.view_summary

    return [capo_connect.types.view_summary._redact_sensitive(item) for item in value]
