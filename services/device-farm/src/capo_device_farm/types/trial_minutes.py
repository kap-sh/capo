"""Generated from Smithy shape ``com.amazonaws.devicefarm#TrialMinutes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.double


class TrialMinutes(TypedDict, closed=True):
    total: NotRequired["capo_device_farm.types.double.Double"]
    """<p>The total number of free trial minutes that the account started with.</p>"""
    remaining: NotRequired["capo_device_farm.types.double.Double"]
    """<p>The number of free trial minutes remaining in the account.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TrialMinutes:
    out: TrialMinutes = {}  # type: ignore[typeddict-item]
    if data.get("total") is not None:
        out["total"] = float(data["total"])
    if data.get("remaining") is not None:
        out["remaining"] = float(data["remaining"])
    return out
