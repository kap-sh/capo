"""Generated from Smithy shape ``com.amazonaws.appmonetization#FeatureScoreMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.feature_name
    import capo_appmonetization.types.feature_score

FeatureScoreMap: TypeAlias = dict[
    "capo_appmonetization.types.feature_name.FeatureName",
    "capo_appmonetization.types.feature_score.FeatureScore",
]


# --- restJson1 ser/de ---
def serialize_json(input_to_serialize: FeatureScoreMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = (
            "NaN"
            if value != value
            else "Infinity"
            if value == float("inf")
            else "-Infinity"
            if value == float("-inf")
            else value
        )
    return out


def deserialize_json(data: dict) -> FeatureScoreMap:
    out: FeatureScoreMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = float(value)
    return out
