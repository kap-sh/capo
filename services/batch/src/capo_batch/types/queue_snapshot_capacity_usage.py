"""Generated from Smithy shape ``com.amazonaws.batch#QueueSnapshotCapacityUsage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.double
    import capo_batch.types.string


class QueueSnapshotCapacityUsage(TypedDict, closed=True):
    capacity_unit: NotRequired["capo_batch.types.string.String"]
    """<p>The unit of measure for the capacity usage. For compute jobs, this is <code>VCPU</code> for Amazon EC2 and <code>cpu</code> for Amazon EKS. For service jobs, this is the instance type.</p>"""
    quantity: NotRequired["capo_batch.types.double.Double"]
    """<p>The quantity of capacity being used in the queue snapshot, measured in the units specified by <code>capacityUnit</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> QueueSnapshotCapacityUsage:
    out: QueueSnapshotCapacityUsage = {}  # type: ignore[typeddict-item]
    if data.get("capacityUnit") is not None:
        out["capacity_unit"] = data["capacityUnit"]
    if data.get("quantity") is not None:
        out["quantity"] = float(data["quantity"])
    return out
