"""Generated from Smithy shape ``com.amazonaws.glue#CancelMLTaskRunRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.hash_string


class CancelMLTaskRunRequest(TypedDict, closed=True):
    transform_id: "capo_glue.types.hash_string.HashString"
    """<p>The unique identifier of the machine learning transform.</p>"""
    task_run_id: "capo_glue.types.hash_string.HashString"
    """<p>A unique identifier for the task run.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CancelMLTaskRunRequest) -> dict:
    out: dict = {}
    out["TransformId"] = value["transform_id"]
    out["TaskRunId"] = value["task_run_id"]
    return out
