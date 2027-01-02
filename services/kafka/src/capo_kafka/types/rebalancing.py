"""Generated from Smithy shape ``com.amazonaws.kafka#Rebalancing``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.rebalancing_status


class Rebalancing(TypedDict, closed=True):
    status: NotRequired["capo_kafka.types.rebalancing_status.RebalancingStatus"]
    """<p>Intelligent rebalancing status. The default intelligent rebalancing status is ACTIVE for all new Express-based clusters.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Rebalancing) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_kafka.types.rebalancing_status

        out["status"] = capo_kafka.types.rebalancing_status._serialize_json(
            value["status"]
        )
    return out


def _deserialize_json(data: dict) -> Rebalancing:
    out: Rebalancing = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_kafka.types.rebalancing_status

        out["status"] = capo_kafka.types.rebalancing_status._deserialize_json(
            data["status"]
        )
    return out
