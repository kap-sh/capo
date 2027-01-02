"""Generated from Smithy shape ``com.amazonaws.datazone#NotebookSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.notebook_summary

NotebookSummaryList: TypeAlias = list[
    "capo_datazone.types.notebook_summary.NotebookSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NotebookSummaryList:
    import capo_datazone.types.notebook_summary

    out: NotebookSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.notebook_summary._deserialize_json(item))
    return out


def _redact_sensitive(value: NotebookSummaryList) -> list[Any]:
    import capo_datazone.types.notebook_summary

    return [
        capo_datazone.types.notebook_summary._redact_sensitive(item) for item in value
    ]
