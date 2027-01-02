"""Generated from Smithy shape ``com.amazonaws.kafka#ZookeeperAccess``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__boolean


class ZookeeperAccess(TypedDict, closed=True):
    enabled: NotRequired["capo_kafka.types.__boolean.__boolean"]
    """<p>Zookeeper Access was on or off for the cluster</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ZookeeperAccess) -> dict:
    out: dict = {}
    if "enabled" in value:
        out["enabled"] = value["enabled"]
    return out


def _deserialize_json(data: dict) -> ZookeeperAccess:
    out: ZookeeperAccess = {}  # type: ignore[typeddict-item]
    if data.get("enabled") is not None:
        out["enabled"] = data["enabled"]
    return out
