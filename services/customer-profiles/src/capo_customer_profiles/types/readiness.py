"""Generated from Smithy shape ``com.amazonaws.customerprofiles#Readiness``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.percentage_integer
    import capo_customer_profiles.types.text


class Readiness(TypedDict, closed=True):
    progress_percentage: NotRequired[
        "capo_customer_profiles.types.percentage_integer.percentageInteger"
    ]
    """<p>Approximately how far the Calculated Attribute creation is from completion.</p>"""
    message: NotRequired["capo_customer_profiles.types.text.text"]
    """<p>Any customer messaging.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Readiness:
    out: Readiness = {}  # type: ignore[typeddict-item]
    if data.get("ProgressPercentage") is not None:
        out["progress_percentage"] = data["ProgressPercentage"]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
