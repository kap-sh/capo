"""Generated from Smithy shape ``com.amazonaws.neptunegraph#ImportTaskSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_neptune_graph.types.import_task_summary

ImportTaskSummaryList: TypeAlias = list[
    "capo_neptune_graph.types.import_task_summary.ImportTaskSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ImportTaskSummaryList:
    import capo_neptune_graph.types.import_task_summary

    out: ImportTaskSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_neptune_graph.types.import_task_summary._deserialize_json(item))
    return out
