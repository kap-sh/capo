"""Generated from Smithy shape ``com.amazonaws.appmonetization#CustomerType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.customer_segment_share
    import capo_appmonetization.types.customer_type_name
    import capo_appmonetization.types.feature_weight_map
    import capo_appmonetization.types.segment_multiplier
    import capo_appmonetization.types.usage_spread


class CustomerType(TypedDict, closed=True):
    name: "capo_appmonetization.types.customer_type_name.CustomerTypeName"
    """Short name of the customer type, for example `solo devs`."""
    share: "capo_appmonetization.types.customer_segment_share.CustomerSegmentShare"
    """Share of users of this type. Shares are relative: they are scaled to sum to 100."""
    usage_multiplier: "capo_appmonetization.types.segment_multiplier.SegmentMultiplier"
    """Uses per month as a multiple of each action's `typicalMonthlyUsage` (2 = twice as many)."""
    value_per_use_multiplier: (
        "capo_appmonetization.types.segment_multiplier.SegmentMultiplier"
    )
    """Value of one use as a multiple of an ordinary user's (0.5 = half, 2 = twice)."""
    usage_spread: NotRequired["capo_appmonetization.types.usage_spread.UsageSpread"]
    """How similar customers of this type are in how much they use the app. Absent: the segment's default."""
    feature_weights: NotRequired[
        "capo_appmonetization.types.feature_weight_map.FeatureWeightMap"
    ]
    """How much each characteristic in `features` matters to this type, when it differs from the shared `features.weights`. Absent: `features.weights` (equal weights when that is absent too). Used only when a comparable or an outside option in `alternatives` is scored by `features`; sent otherwise, it is rejected."""


# --- restJson1 ser/de ---
def serialize_json(value: CustomerType) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    out["share"] = (
        "NaN"
        if value["share"] != value["share"]
        else "Infinity"
        if value["share"] == float("inf")
        else "-Infinity"
        if value["share"] == float("-inf")
        else value["share"]
    )
    out["usageMultiplier"] = (
        "NaN"
        if value["usage_multiplier"] != value["usage_multiplier"]
        else "Infinity"
        if value["usage_multiplier"] == float("inf")
        else "-Infinity"
        if value["usage_multiplier"] == float("-inf")
        else value["usage_multiplier"]
    )
    out["valuePerUseMultiplier"] = (
        "NaN"
        if value["value_per_use_multiplier"] != value["value_per_use_multiplier"]
        else "Infinity"
        if value["value_per_use_multiplier"] == float("inf")
        else "-Infinity"
        if value["value_per_use_multiplier"] == float("-inf")
        else value["value_per_use_multiplier"]
    )
    if "usage_spread" in value:
        import capo_appmonetization.types.usage_spread

        out["usageSpread"] = capo_appmonetization.types.usage_spread.serialize_json(
            value["usage_spread"]
        )
    if "feature_weights" in value:
        import capo_appmonetization.types.feature_weight_map

        out["featureWeights"] = (
            capo_appmonetization.types.feature_weight_map.serialize_json(
                value["feature_weights"]
            )
        )
    return out


def deserialize_json(data: dict) -> CustomerType:
    out: CustomerType = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("share") is not None:
        out["share"] = float(data["share"])
    else:
        out["share"] = 0.0
    if data.get("usageMultiplier") is not None:
        out["usage_multiplier"] = float(data["usageMultiplier"])
    else:
        out["usage_multiplier"] = 0.0
    if data.get("valuePerUseMultiplier") is not None:
        out["value_per_use_multiplier"] = float(data["valuePerUseMultiplier"])
    else:
        out["value_per_use_multiplier"] = 0.0
    if data.get("usageSpread") is not None:
        import capo_appmonetization.types.usage_spread

        out["usage_spread"] = capo_appmonetization.types.usage_spread.deserialize_json(
            data["usageSpread"]
        )
    if data.get("featureWeights") is not None:
        import capo_appmonetization.types.feature_weight_map

        out["feature_weights"] = (
            capo_appmonetization.types.feature_weight_map.deserialize_json(
                data["featureWeights"]
            )
        )
    return out
