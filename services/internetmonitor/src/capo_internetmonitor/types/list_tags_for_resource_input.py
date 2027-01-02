"""Generated from Smithy shape ``com.amazonaws.internetmonitor#ListTagsForResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_internetmonitor.types.monitor_arn


class ListTagsForResourceInput(TypedDict, closed=True):
    resource_arn: "capo_internetmonitor.types.monitor_arn.MonitorArn"
    """<p>The Amazon Resource Name (ARN) for a resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagsForResourceInput) -> dict:
    out: dict = {}
    return out
