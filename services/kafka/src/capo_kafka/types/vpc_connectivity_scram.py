"""Generated from Smithy shape ``com.amazonaws.kafka#VpcConnectivityScram``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__boolean


class VpcConnectivityScram(TypedDict, closed=True):
    enabled: NotRequired["capo_kafka.types.__boolean.__boolean"]
    """<p>SASL/SCRAM authentication is on or off for VPC connectivity.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: VpcConnectivityScram) -> dict:
    out: dict = {}
    if "enabled" in value:
        out["enabled"] = value["enabled"]
    return out


def _deserialize_json(data: dict) -> VpcConnectivityScram:
    out: VpcConnectivityScram = {}  # type: ignore[typeddict-item]
    if data.get("enabled") is not None:
        out["enabled"] = data["enabled"]
    return out
