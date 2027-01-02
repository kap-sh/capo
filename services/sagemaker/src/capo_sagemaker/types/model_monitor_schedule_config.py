"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelMonitorScheduleConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.string


class ModelMonitorScheduleConfig(TypedDict, closed=True):
    schedule_expression: NotRequired["capo_sagemaker.types.string.String"]
    """<p>The schedule expression for the model monitor configuration.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModelMonitorScheduleConfig) -> dict:
    out: dict = {}
    if "schedule_expression" in value:
        out["ScheduleExpression"] = value["schedule_expression"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> ModelMonitorScheduleConfig:
    out: ModelMonitorScheduleConfig = {}  # type: ignore[typeddict-item]
    if data.get("ScheduleExpression") is not None:
        out["schedule_expression"] = data["ScheduleExpression"]
    return out
