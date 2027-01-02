"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#ProvisionedCapacityUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.__integer
    import capo_kafkaconnect.types.__integer_min1_max8


class ProvisionedCapacityUpdate(TypedDict, closed=True):
    mcu_count: "capo_kafkaconnect.types.__integer_min1_max8.__integerMin1Max8"
    """<p>The number of microcontroller units (MCUs) allocated to each connector worker. The valid values are 1,2,4,8.</p>"""
    worker_count: "capo_kafkaconnect.types.__integer.__integer"
    """<p>The number of workers that are allocated to the connector.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ProvisionedCapacityUpdate) -> dict:
    out: dict = {}
    out["mcuCount"] = value.get("mcu_count", 0)
    out["workerCount"] = value.get("worker_count", 0)
    return out
