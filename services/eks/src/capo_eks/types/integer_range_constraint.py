"""Generated from Smithy shape ``com.amazonaws.eks#IntegerRangeConstraint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.boxed_integer


class IntegerRangeConstraint(TypedDict, closed=True):
    min: NotRequired["capo_eks.types.boxed_integer.BoxedInteger"]
    """<p>The minimum allowed value.</p>"""
    max: NotRequired["capo_eks.types.boxed_integer.BoxedInteger"]
    """<p>The maximum allowed value.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IntegerRangeConstraint:
    out: IntegerRangeConstraint = {}  # type: ignore[typeddict-item]
    if data.get("min") is not None:
        out["min"] = data["min"]
    if data.get("max") is not None:
        out["max"] = data["max"]
    return out
