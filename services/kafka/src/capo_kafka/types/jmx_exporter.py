"""Generated from Smithy shape ``com.amazonaws.kafka#JmxExporter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__boolean


class JmxExporter(TypedDict, closed=True):
    enabled_in_broker: NotRequired["capo_kafka.types.__boolean.__boolean"]
    """<p>Indicates whether you want to turn on or turn off the JMX Exporter.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> JmxExporter:
    out: JmxExporter = {}  # type: ignore[typeddict-item]
    if data.get("enabledInBroker") is not None:
        out["enabled_in_broker"] = data["enabledInBroker"]
    return out
