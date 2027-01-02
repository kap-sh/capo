"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ObservabilityAlarmInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.cloud_watch_alarm_arn


class ObservabilityAlarmInput(TypedDict, closed=True):
    alarm_arn: "capo_resiliencehubv2.types.cloud_watch_alarm_arn.CloudWatchAlarmArn"
    """<p>The ARN of the CloudWatch alarm.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ObservabilityAlarmInput) -> dict:
    out: dict = {}
    out["alarmArn"] = value["alarm_arn"]
    return out
