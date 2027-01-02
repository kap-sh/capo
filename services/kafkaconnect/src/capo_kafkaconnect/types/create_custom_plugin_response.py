"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#CreateCustomPluginResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.__long
    import capo_kafkaconnect.types.__string
    import capo_kafkaconnect.types.custom_plugin_state


class CreateCustomPluginResponse(TypedDict, closed=True):
    custom_plugin_arn: NotRequired["capo_kafkaconnect.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) that Amazon assigned to the custom plugin.</p>"""
    custom_plugin_state: NotRequired[
        "capo_kafkaconnect.types.custom_plugin_state.CustomPluginState"
    ]
    """<p>The state of the custom plugin.</p>"""
    name: NotRequired["capo_kafkaconnect.types.__string.__string"]
    """<p>The name of the custom plugin.</p>"""
    revision: "capo_kafkaconnect.types.__long.__long"
    """<p>The revision of the custom plugin.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateCustomPluginResponse:
    out: CreateCustomPluginResponse = {}  # type: ignore[typeddict-item]
    if data.get("customPluginArn") is not None:
        out["custom_plugin_arn"] = data["customPluginArn"]
    if data.get("customPluginState") is not None:
        out["custom_plugin_state"] = data["customPluginState"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("revision") is not None:
        out["revision"] = data["revision"]
    else:
        out["revision"] = 0
    return out
