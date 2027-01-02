"""Generated from Smithy shape ``com.amazonaws.glue#TaskRunProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.export_labels_task_run_properties
    import capo_glue.types.find_matches_task_run_properties
    import capo_glue.types.import_labels_task_run_properties
    import capo_glue.types.labeling_set_generation_task_run_properties
    import capo_glue.types.task_type


class TaskRunProperties(TypedDict, closed=True):
    task_type: NotRequired["capo_glue.types.task_type.TaskType"]
    """<p>The type of task run.</p>"""
    import_labels_task_run_properties: NotRequired[
        "capo_glue.types.import_labels_task_run_properties.ImportLabelsTaskRunProperties"
    ]
    """<p>The configuration properties for an importing labels task run.</p>"""
    export_labels_task_run_properties: NotRequired[
        "capo_glue.types.export_labels_task_run_properties.ExportLabelsTaskRunProperties"
    ]
    """<p>The configuration properties for an exporting labels task run.</p>"""
    labeling_set_generation_task_run_properties: NotRequired[
        "capo_glue.types.labeling_set_generation_task_run_properties.LabelingSetGenerationTaskRunProperties"
    ]
    """<p>The configuration properties for a labeling set generation task run.</p>"""
    find_matches_task_run_properties: NotRequired[
        "capo_glue.types.find_matches_task_run_properties.FindMatchesTaskRunProperties"
    ]
    """<p>The configuration properties for a find matches task run.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TaskRunProperties:
    out: TaskRunProperties = {}  # type: ignore[typeddict-item]
    if data.get("TaskType") is not None:
        import capo_glue.types.task_type

        out["task_type"] = capo_glue.types.task_type._deserialize_aws_json_1_1(
            data["TaskType"]
        )
    if data.get("ImportLabelsTaskRunProperties") is not None:
        import capo_glue.types.import_labels_task_run_properties

        out["import_labels_task_run_properties"] = (
            capo_glue.types.import_labels_task_run_properties._deserialize_aws_json_1_1(
                data["ImportLabelsTaskRunProperties"]
            )
        )
    if data.get("ExportLabelsTaskRunProperties") is not None:
        import capo_glue.types.export_labels_task_run_properties

        out["export_labels_task_run_properties"] = (
            capo_glue.types.export_labels_task_run_properties._deserialize_aws_json_1_1(
                data["ExportLabelsTaskRunProperties"]
            )
        )
    if data.get("LabelingSetGenerationTaskRunProperties") is not None:
        import capo_glue.types.labeling_set_generation_task_run_properties

        out["labeling_set_generation_task_run_properties"] = (
            capo_glue.types.labeling_set_generation_task_run_properties._deserialize_aws_json_1_1(
                data["LabelingSetGenerationTaskRunProperties"]
            )
        )
    if data.get("FindMatchesTaskRunProperties") is not None:
        import capo_glue.types.find_matches_task_run_properties

        out["find_matches_task_run_properties"] = (
            capo_glue.types.find_matches_task_run_properties._deserialize_aws_json_1_1(
                data["FindMatchesTaskRunProperties"]
            )
        )
    return out
