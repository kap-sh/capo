"""Generated from Smithy shape ``com.amazonaws.appmonetization#OutsideOption``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.alternative_quality
    import capo_appmonetization.types.comparable_name
    import capo_appmonetization.types.cost_amount
    import capo_appmonetization.types.feature_score_map


class OutsideOption(TypedDict, closed=True):
    name: "capo_appmonetization.types.comparable_name.ComparableName"
    """Short name, for example `write it by hand`."""
    monthly_cost: "capo_appmonetization.types.cost_amount.CostAmount"
    """What it costs a typical customer per month, in USD, for example the hours they spend on it times what an hour of their time is worth. Give the full cost: when an action's value is above 0, it is weighed at the value share (see `valueShare`), the same as the hours it stands for."""
    quality: NotRequired[
        "capo_appmonetization.types.alternative_quality.AlternativeQuality"
    ]
    """How good it is compared with this app, where this app is 1."""
    features: NotRequired[
        "capo_appmonetization.types.feature_score_map.FeatureScoreMap"
    ]
    """Its scores on the characteristics in `features`, instead of `quality`."""


# --- restJson1 ser/de ---
def serialize_json(value: OutsideOption) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    out["monthlyCost"] = (
        "NaN"
        if value["monthly_cost"] != value["monthly_cost"]
        else "Infinity"
        if value["monthly_cost"] == float("inf")
        else "-Infinity"
        if value["monthly_cost"] == float("-inf")
        else value["monthly_cost"]
    )
    if "quality" in value:
        out["quality"] = (
            "NaN"
            if value["quality"] != value["quality"]
            else "Infinity"
            if value["quality"] == float("inf")
            else "-Infinity"
            if value["quality"] == float("-inf")
            else value["quality"]
        )
    if "features" in value:
        import capo_appmonetization.types.feature_score_map

        out["features"] = capo_appmonetization.types.feature_score_map.serialize_json(
            value["features"]
        )
    return out


def deserialize_json(data: dict) -> OutsideOption:
    out: OutsideOption = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("monthlyCost") is not None:
        out["monthly_cost"] = float(data["monthlyCost"])
    else:
        out["monthly_cost"] = 0.0
    if data.get("quality") is not None:
        out["quality"] = float(data["quality"])
    if data.get("features") is not None:
        import capo_appmonetization.types.feature_score_map

        out["features"] = capo_appmonetization.types.feature_score_map.deserialize_json(
            data["features"]
        )
    return out
