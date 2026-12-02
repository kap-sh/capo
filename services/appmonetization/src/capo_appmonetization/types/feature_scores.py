"""Generated from Smithy shape ``com.amazonaws.appmonetization#FeatureScores``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.feature_score_map
    import capo_appmonetization.types.feature_weight_map


class FeatureScores(TypedDict, closed=True):
    app_scores: "capo_appmonetization.types.feature_score_map.FeatureScoreMap"
    """This app's score on each characteristic, from 0 to 1 against the best in class."""
    weights: NotRequired[
        "capo_appmonetization.types.feature_weight_map.FeatureWeightMap"
    ]
    """How much each characteristic matters, shared by every customer type that has no `featureWeights` of its own; they also rank the comparables when more than 5 are usable. Weights are relative. Absent: equal weights."""


# --- restJson1 ser/de ---
def serialize_json(value: FeatureScores) -> dict:
    out: dict = {}
    import capo_appmonetization.types.feature_score_map

    out["appScores"] = capo_appmonetization.types.feature_score_map.serialize_json(
        value["app_scores"]
    )
    if "weights" in value:
        import capo_appmonetization.types.feature_weight_map

        out["weights"] = capo_appmonetization.types.feature_weight_map.serialize_json(
            value["weights"]
        )
    return out


def deserialize_json(data: dict) -> FeatureScores:
    out: FeatureScores = {}  # type: ignore[typeddict-item]
    if data.get("appScores") is not None:
        import capo_appmonetization.types.feature_score_map

        out["app_scores"] = (
            capo_appmonetization.types.feature_score_map.deserialize_json(
                data["appScores"]
            )
        )
    else:
        out["app_scores"] = {}
    if data.get("weights") is not None:
        import capo_appmonetization.types.feature_weight_map

        out["weights"] = capo_appmonetization.types.feature_weight_map.deserialize_json(
            data["weights"]
        )
    return out
