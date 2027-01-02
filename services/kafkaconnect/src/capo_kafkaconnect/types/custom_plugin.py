"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#CustomPlugin``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.__long_min1
    import capo_kafkaconnect.types.__string


class CustomPlugin(TypedDict, closed=True):
    custom_plugin_arn: "capo_kafkaconnect.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) of the custom plugin.</p>"""
    revision: "capo_kafkaconnect.types.__long_min1.__longMin1"
    """<p>The revision of the custom plugin.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CustomPlugin) -> dict:
    out: dict = {}
    out["customPluginArn"] = value["custom_plugin_arn"]
    out["revision"] = value.get("revision", 0)
    return out
