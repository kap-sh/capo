"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeInstanceEventWindowsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.instance_event_window_set
    import capo_ec2.types.string


class DescribeInstanceEventWindowsResult(TypedDict, closed=True):
    instance_event_windows: NotRequired[
        "capo_ec2.types.instance_event_window_set.InstanceEventWindowSet"
    ]
    """<p>Information about the event windows.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return. </p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeInstanceEventWindowsResult:
    out: DescribeInstanceEventWindowsResult = {}  # type: ignore[typeddict-item]
    child_instance_event_windows = el.find("instanceEventWindowSet")
    if child_instance_event_windows is not None:
        import capo_ec2.types.instance_event_window_set

        out["instance_event_windows"] = (
            capo_ec2.types.instance_event_window_set._deserialize_ec2_query(
                child_instance_event_windows
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
