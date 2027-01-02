"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#DeleteCustomPluginRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.__string


class DeleteCustomPluginRequest(TypedDict, closed=True):
    custom_plugin_arn: "capo_kafkaconnect.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) of the custom plugin that you want to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteCustomPluginRequest) -> dict:
    out: dict = {}
    return out
