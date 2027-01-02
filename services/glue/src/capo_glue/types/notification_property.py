"""Generated from Smithy shape ``com.amazonaws.glue#NotificationProperty``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.notify_delay_after


class NotificationProperty(TypedDict, closed=True):
    notify_delay_after: NotRequired[
        "capo_glue.types.notify_delay_after.NotifyDelayAfter"
    ]
    """<p>After a job run starts, the number of minutes to wait before sending a job run delay notification.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: NotificationProperty) -> dict:
    out: dict = {}
    if "notify_delay_after" in value:
        out["NotifyDelayAfter"] = value["notify_delay_after"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> NotificationProperty:
    out: NotificationProperty = {}  # type: ignore[typeddict-item]
    if data.get("NotifyDelayAfter") is not None:
        out["notify_delay_after"] = data["NotifyDelayAfter"]
    return out
