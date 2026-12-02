"""Generated from Smithy shape ``com.amazonaws.appmonetization#CheckoutDropOff``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.checkout_drop_off_share


class CheckoutDropOff(TypedDict, closed=True):
    free_plan: NotRequired[
        "capo_appmonetization.types.checkout_drop_off_share.CheckoutDropOffShare"
    ]
    """Share of buyers who start signing up for a Free plan but don't finish. In [0, 1); 1 is rejected. Absent: the service's benchmark for that pricing model."""
    flat: NotRequired[
        "capo_appmonetization.types.checkout_drop_off_share.CheckoutDropOffShare"
    ]
    """Share of buyers who start a checkout for a flat plan but don't finish. In [0, 1); 1 is rejected. Absent: the service's benchmark for that pricing model."""
    per_use: NotRequired[
        "capo_appmonetization.types.checkout_drop_off_share.CheckoutDropOffShare"
    ]
    """Share of buyers who start a checkout for per-use pricing but don't finish. In [0, 1); 1 is rejected. Absent: the service's benchmark for that pricing model."""
    tiered: NotRequired[
        "capo_appmonetization.types.checkout_drop_off_share.CheckoutDropOffShare"
    ]
    """Share of buyers who start a checkout for a tiered plan but don't finish. In [0, 1); 1 is rejected. Absent: the service's benchmark for that pricing model."""


# --- restJson1 ser/de ---
def serialize_json(value: CheckoutDropOff) -> dict:
    out: dict = {}
    if "free_plan" in value:
        out["freePlan"] = (
            "NaN"
            if value["free_plan"] != value["free_plan"]
            else "Infinity"
            if value["free_plan"] == float("inf")
            else "-Infinity"
            if value["free_plan"] == float("-inf")
            else value["free_plan"]
        )
    if "flat" in value:
        out["flat"] = (
            "NaN"
            if value["flat"] != value["flat"]
            else "Infinity"
            if value["flat"] == float("inf")
            else "-Infinity"
            if value["flat"] == float("-inf")
            else value["flat"]
        )
    if "per_use" in value:
        out["perUse"] = (
            "NaN"
            if value["per_use"] != value["per_use"]
            else "Infinity"
            if value["per_use"] == float("inf")
            else "-Infinity"
            if value["per_use"] == float("-inf")
            else value["per_use"]
        )
    if "tiered" in value:
        out["tiered"] = (
            "NaN"
            if value["tiered"] != value["tiered"]
            else "Infinity"
            if value["tiered"] == float("inf")
            else "-Infinity"
            if value["tiered"] == float("-inf")
            else value["tiered"]
        )
    return out


def deserialize_json(data: dict) -> CheckoutDropOff:
    out: CheckoutDropOff = {}  # type: ignore[typeddict-item]
    if data.get("freePlan") is not None:
        out["free_plan"] = float(data["freePlan"])
    if data.get("flat") is not None:
        out["flat"] = float(data["flat"])
    if data.get("perUse") is not None:
        out["per_use"] = float(data["perUse"])
    if data.get("tiered") is not None:
        out["tiered"] = float(data["tiered"])
    return out
