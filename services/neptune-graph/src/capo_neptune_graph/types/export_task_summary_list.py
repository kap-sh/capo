"""Generated from Smithy shape ``com.amazonaws.neptunegraph#ExportTaskSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_neptune_graph.types.export_task_summary

ExportTaskSummaryList: TypeAlias = list[
    "capo_neptune_graph.types.export_task_summary.ExportTaskSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ExportTaskSummaryList:
    import capo_neptune_graph.types.export_task_summary

    out: ExportTaskSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_neptune_graph.types.export_task_summary._deserialize_json(item))
    return out
