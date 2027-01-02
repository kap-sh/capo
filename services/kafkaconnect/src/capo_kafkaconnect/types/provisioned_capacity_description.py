"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#ProvisionedCapacityDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.__integer


class ProvisionedCapacityDescription(TypedDict, closed=True):
    mcu_count: "capo_kafkaconnect.types.__integer.__integer"
    """<p>The number of microcontroller units (MCUs) allocated to each connector worker. The valid values are 1,2,4,8.</p>"""
    worker_count: "capo_kafkaconnect.types.__integer.__integer"
    """<p>The number of workers that are allocated to the connector.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProvisionedCapacityDescription:
    out: ProvisionedCapacityDescription = {}  # type: ignore[typeddict-item]
    if data.get("mcuCount") is not None:
        out["mcu_count"] = data["mcuCount"]
    else:
        out["mcu_count"] = 0
    if data.get("workerCount") is not None:
        out["worker_count"] = data["workerCount"]
    else:
        out["worker_count"] = 0
    return out
