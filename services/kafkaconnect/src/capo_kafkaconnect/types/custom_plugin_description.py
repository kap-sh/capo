"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#CustomPluginDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.__long
    import capo_kafkaconnect.types.__string


class CustomPluginDescription(TypedDict, closed=True):
    custom_plugin_arn: NotRequired["capo_kafkaconnect.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the custom plugin.</p>"""
    revision: "capo_kafkaconnect.types.__long.__long"
    """<p>The revision of the custom plugin.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CustomPluginDescription:
    out: CustomPluginDescription = {}  # type: ignore[typeddict-item]
    if data.get("customPluginArn") is not None:
        out["custom_plugin_arn"] = data["customPluginArn"]
    if data.get("revision") is not None:
        out["revision"] = data["revision"]
    else:
        out["revision"] = 0
    return out
