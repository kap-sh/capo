"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#Plugin``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.custom_plugin


class Plugin(TypedDict, closed=True):
    custom_plugin: "capo_kafkaconnect.types.custom_plugin.CustomPlugin"
    """<p>Details about a custom plugin.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Plugin) -> dict:
    out: dict = {}
    import capo_kafkaconnect.types.custom_plugin

    out["customPlugin"] = capo_kafkaconnect.types.custom_plugin._serialize_json(
        value["custom_plugin"]
    )
    return out
