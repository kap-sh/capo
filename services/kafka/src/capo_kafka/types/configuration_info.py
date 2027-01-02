"""Generated from Smithy shape ``com.amazonaws.kafka#ConfigurationInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__long
    import capo_kafka.types.__string


class ConfigurationInfo(TypedDict, closed=True):
    arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>ARN of the configuration to use.</p>"""
    revision: NotRequired["capo_kafka.types.__long.__long"]
    """<p>The revision of the configuration to use.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ConfigurationInfo) -> dict:
    out: dict = {}
    if "arn" in value:
        out["arn"] = value["arn"]
    if "revision" in value:
        out["revision"] = value["revision"]
    return out


def _deserialize_json(data: dict) -> ConfigurationInfo:
    out: ConfigurationInfo = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("revision") is not None:
        out["revision"] = data["revision"]
    return out
