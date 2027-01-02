"""Generated from Smithy shape ``com.amazonaws.sagemaker#Alarm``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.alarm_name


class Alarm(TypedDict, closed=True):
    alarm_name: NotRequired["capo_sagemaker.types.alarm_name.AlarmName"]
    """<p>The name of a CloudWatch alarm in your account.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Alarm) -> dict:
    out: dict = {}
    if "alarm_name" in value:
        out["AlarmName"] = value["alarm_name"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> Alarm:
    out: Alarm = {}  # type: ignore[typeddict-item]
    if data.get("AlarmName") is not None:
        out["alarm_name"] = data["AlarmName"]
    return out
