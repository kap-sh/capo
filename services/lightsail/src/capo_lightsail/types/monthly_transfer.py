"""Generated from Smithy shape ``com.amazonaws.lightsail#MonthlyTransfer``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.integer


class MonthlyTransfer(TypedDict, closed=True):
    gb_per_month_allocated: NotRequired["capo_lightsail.types.integer.integer"]
    """<p>The amount allocated per month (in GB).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MonthlyTransfer:
    out: MonthlyTransfer = {}  # type: ignore[typeddict-item]
    if data.get("gbPerMonthAllocated") is not None:
        out["gb_per_month_allocated"] = data["gbPerMonthAllocated"]
    return out
