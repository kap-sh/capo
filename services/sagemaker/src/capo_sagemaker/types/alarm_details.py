"""Generated from Smithy shape ``com.amazonaws.sagemaker#AlarmDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.alarm_name


class AlarmDetails(TypedDict, closed=True):
    alarm_name: NotRequired["capo_sagemaker.types.alarm_name.AlarmName"]
    """<p>The name of the alarm.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AlarmDetails) -> dict:
    out: dict = {}
    if "alarm_name" in value:
        out["AlarmName"] = value["alarm_name"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> AlarmDetails:
    out: AlarmDetails = {}  # type: ignore[typeddict-item]
    if data.get("AlarmName") is not None:
        out["alarm_name"] = data["AlarmName"]
    return out
