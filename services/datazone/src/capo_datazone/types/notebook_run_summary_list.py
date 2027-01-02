"""Generated from Smithy shape ``com.amazonaws.datazone#NotebookRunSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.notebook_run_summary

NotebookRunSummaryList: TypeAlias = list[
    "capo_datazone.types.notebook_run_summary.NotebookRunSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NotebookRunSummaryList:
    import capo_datazone.types.notebook_run_summary

    out: NotebookRunSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.notebook_run_summary._deserialize_json(item))
    return out
