"""Generated from Smithy shape ``com.amazonaws.kafka#JmxExporterInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__boolean


class JmxExporterInfo(TypedDict, closed=True):
    enabled_in_broker: NotRequired["capo_kafka.types.__boolean.__boolean"]
    """<p>Indicates whether you want to turn on or turn off the JMX Exporter.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: JmxExporterInfo) -> dict:
    out: dict = {}
    if "enabled_in_broker" in value:
        out["enabledInBroker"] = value["enabled_in_broker"]
    return out


def _deserialize_json(data: dict) -> JmxExporterInfo:
    out: JmxExporterInfo = {}  # type: ignore[typeddict-item]
    if data.get("enabledInBroker") is not None:
        out["enabled_in_broker"] = data["enabledInBroker"]
    return out
