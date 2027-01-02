"""Generated from Smithy shape ``com.amazonaws.datapipeline#ReportTaskRunnerHeartbeatOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_data_pipeline.types.boolean


class ReportTaskRunnerHeartbeatOutput(TypedDict, closed=True):
    terminate: "capo_data_pipeline.types.boolean.boolean"
    """<p>Indicates whether the calling task runner should terminate.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ReportTaskRunnerHeartbeatOutput:
    out: ReportTaskRunnerHeartbeatOutput = {}  # type: ignore[typeddict-item]
    if data.get("terminate") is not None:
        out["terminate"] = data["terminate"]
    else:
        out["terminate"] = False
    return out
