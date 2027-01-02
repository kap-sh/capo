"""Generated from Smithy shape ``com.amazonaws.mq#DeleteConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mq.types.__string


class DeleteConfigurationResponse(TypedDict, closed=True):
    configuration_id: NotRequired["capo_mq.types.__string.__string"]
    """<p>The unique ID that Amazon MQ generates for the configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteConfigurationResponse:
    out: DeleteConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("configurationId") is not None:
        out["configuration_id"] = data["configurationId"]
    return out
