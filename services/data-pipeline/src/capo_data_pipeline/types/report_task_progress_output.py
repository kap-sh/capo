"""Generated from Smithy shape ``com.amazonaws.datapipeline#ReportTaskProgressOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_data_pipeline.types.boolean


class ReportTaskProgressOutput(TypedDict, closed=True):
    canceled: "capo_data_pipeline.types.boolean.boolean"
    """<p>If true, the calling task runner should cancel processing of the task. The task runner does not need to call <a>SetTaskStatus</a> for canceled tasks.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ReportTaskProgressOutput:
    out: ReportTaskProgressOutput = {}  # type: ignore[typeddict-item]
    if data.get("canceled") is not None:
        out["canceled"] = data["canceled"]
    else:
        out["canceled"] = False
    return out
