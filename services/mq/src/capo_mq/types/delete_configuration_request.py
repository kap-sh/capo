"""Generated from Smithy shape ``com.amazonaws.mq#DeleteConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mq.types.__string


class DeleteConfigurationRequest(TypedDict, closed=True):
    configuration_id: "capo_mq.types.__string.__string"
    """<p>The unique ID that Amazon MQ generates for the configuration.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteConfigurationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteConfigurationRequest:
    out: DeleteConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("ConfigurationId") is not None:
        out["configuration_id"] = data["ConfigurationId"]
    else:
        out["configuration_id"] = ""
    return out
