"""Generated from Smithy shape ``com.amazonaws.autoscaling#Alarm``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.resource_name
    import capo_auto_scaling.types.xml_string_max_len255


class Alarm(TypedDict, closed=True):
    alarm_name: NotRequired[
        "capo_auto_scaling.types.xml_string_max_len255.XmlStringMaxLen255"
    ]
    """<p>The name of the alarm.</p>"""
    alarm_arn: NotRequired["capo_auto_scaling.types.resource_name.ResourceName"]
    """<p>The Amazon Resource Name (ARN) of the alarm.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> Alarm:
    out: Alarm = {}  # type: ignore[typeddict-item]
    child_alarm_name = el.find("AlarmName")
    if child_alarm_name is not None:
        out["alarm_name"] = str(child_alarm_name.text or "")
    child_alarm_arn = el.find("AlarmARN")
    if child_alarm_arn is not None:
        out["alarm_arn"] = str(child_alarm_arn.text or "")
    return out
