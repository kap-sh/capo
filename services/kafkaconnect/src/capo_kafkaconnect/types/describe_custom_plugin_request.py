"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#DescribeCustomPluginRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.__string


class DescribeCustomPluginRequest(TypedDict, closed=True):
    custom_plugin_arn: "capo_kafkaconnect.types.__string.__string"
    """<p>Returns information about a custom plugin.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeCustomPluginRequest) -> dict:
    out: dict = {}
    return out
