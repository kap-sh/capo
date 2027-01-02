"""Generated from Smithy shape ``com.amazonaws.forecast#MonitorConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.name


class MonitorConfig(TypedDict, closed=True):
    monitor_name: "capo_forecast.types.name.Name"
    """<p>The name of the monitor resource.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MonitorConfig) -> dict:
    out: dict = {}
    out["MonitorName"] = value["monitor_name"]
    return out
