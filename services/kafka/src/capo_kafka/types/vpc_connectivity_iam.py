"""Generated from Smithy shape ``com.amazonaws.kafka#VpcConnectivityIam``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__boolean


class VpcConnectivityIam(TypedDict, closed=True):
    enabled: NotRequired["capo_kafka.types.__boolean.__boolean"]
    """<p>SASL/IAM authentication is on or off for VPC connectivity.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: VpcConnectivityIam) -> dict:
    out: dict = {}
    if "enabled" in value:
        out["enabled"] = value["enabled"]
    return out


def _deserialize_json(data: dict) -> VpcConnectivityIam:
    out: VpcConnectivityIam = {}  # type: ignore[typeddict-item]
    if data.get("enabled") is not None:
        out["enabled"] = data["enabled"]
    return out
