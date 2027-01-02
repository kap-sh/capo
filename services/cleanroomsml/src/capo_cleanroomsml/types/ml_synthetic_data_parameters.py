"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#MLSyntheticDataParameters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cleanroomsml.types.column_classification_details


class MLSyntheticDataParameters(TypedDict, closed=True):
    epsilon: "float"
    """<p>The epsilon value for differential privacy, which controls the privacy-utility tradeoff in synthetic data generation. Lower values provide stronger privacy guarantees but may reduce data utility.</p>"""
    max_membership_inference_attack_score: "float"
    """<p>The maximum acceptable score for membership inference attack vulnerability. Synthetic data generation fails if the score for the resulting data exceeds this threshold.</p>"""
    column_classification: NotRequired[
        "capo_cleanroomsml.types.column_classification_details.ColumnClassificationDetails"
    ]
    """<p>Classification details for data columns that specify how each column should be treated during synthetic data generation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MLSyntheticDataParameters:
    out: MLSyntheticDataParameters = {}  # type: ignore[typeddict-item]
    if data.get("epsilon") is not None:
        out["epsilon"] = float(data["epsilon"])
    else:
        out["epsilon"] = 0.0
    if data.get("maxMembershipInferenceAttackScore") is not None:
        out["max_membership_inference_attack_score"] = float(
            data["maxMembershipInferenceAttackScore"]
        )
    else:
        out["max_membership_inference_attack_score"] = 0.0
    if data.get("columnClassification") is not None:
        import capo_cleanroomsml.types.column_classification_details

        out["column_classification"] = (
            capo_cleanroomsml.types.column_classification_details._deserialize_json(
                data["columnClassification"]
            )
        )
    return out
