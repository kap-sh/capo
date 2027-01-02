"""Generated from Smithy shape ``com.amazonaws.mq#ConfigurationId``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mq.types.__integer
    import capo_mq.types.__string


class ConfigurationId(TypedDict, closed=True):
    id: NotRequired["capo_mq.types.__string.__string"]
    """<p>Required. The unique ID that Amazon MQ generates for the configuration.</p>"""
    revision: NotRequired["capo_mq.types.__integer.__integer"]
    """<p>The revision number of the configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ConfigurationId) -> dict:
    out: dict = {}
    if "id" in value:
        out["id"] = value["id"]
    if "revision" in value:
        out["revision"] = value["revision"]
    return out


def _deserialize_json(data: dict) -> ConfigurationId:
    out: ConfigurationId = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("revision") is not None:
        out["revision"] = data["revision"]
    return out
