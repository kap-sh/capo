"""Generated from Smithy shape ``com.amazonaws.eks#PortRangeConstraints``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.integer_range_constraint


class PortRangeConstraints(TypedDict, closed=True):
    min_port: NotRequired[
        "capo_eks.types.integer_range_constraint.IntegerRangeConstraint"
    ]
    """<p>The constraints for the minimum port value.</p>"""
    max_port: NotRequired[
        "capo_eks.types.integer_range_constraint.IntegerRangeConstraint"
    ]
    """<p>The constraints for the maximum port value.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PortRangeConstraints:
    out: PortRangeConstraints = {}  # type: ignore[typeddict-item]
    if data.get("minPort") is not None:
        import capo_eks.types.integer_range_constraint

        out["min_port"] = capo_eks.types.integer_range_constraint._deserialize_json(
            data["minPort"]
        )
    if data.get("maxPort") is not None:
        import capo_eks.types.integer_range_constraint

        out["max_port"] = capo_eks.types.integer_range_constraint._deserialize_json(
            data["maxPort"]
        )
    return out
