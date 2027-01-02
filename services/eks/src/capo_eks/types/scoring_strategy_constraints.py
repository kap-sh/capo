"""Generated from Smithy shape ``com.amazonaws.eks#ScoringStrategyConstraints``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.allowed_values_constraint
    import capo_eks.types.resource_constraints


class ScoringStrategyConstraints(TypedDict, closed=True):
    scoring_strategy: NotRequired[
        "capo_eks.types.allowed_values_constraint.AllowedValuesConstraint"
    ]
    """<p>The allowed values for the scoring strategy type.</p>"""
    resources: NotRequired["capo_eks.types.resource_constraints.ResourceConstraints"]
    """<p>The constraints for resource weights.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ScoringStrategyConstraints:
    out: ScoringStrategyConstraints = {}  # type: ignore[typeddict-item]
    if data.get("scoringStrategy") is not None:
        import capo_eks.types.allowed_values_constraint

        out["scoring_strategy"] = (
            capo_eks.types.allowed_values_constraint._deserialize_json(
                data["scoringStrategy"]
            )
        )
    if data.get("resources") is not None:
        import capo_eks.types.resource_constraints

        out["resources"] = capo_eks.types.resource_constraints._deserialize_json(
            data["resources"]
        )
    return out
