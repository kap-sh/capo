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
def _serialize_json(value: CustomerType) -> dict:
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

        out["usageSpread"] = capo_appmonetization.types.usage_spread._serialize_json(
            value["usage_spread"]
        )
    if "feature_weights" in value:
        import capo_appmonetization.types.feature_weight_map

        out["featureWeights"] = (
            capo_appmonetization.types.feature_weight_map._serialize_json(
                value["feature_weights"]
            )
        )
    return out
