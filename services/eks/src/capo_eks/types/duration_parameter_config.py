"""Generated from Smithy shape ``com.amazonaws.eks#DurationParameterConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.duration_constraints
    import capo_eks.types.string


class DurationParameterConfig(TypedDict, closed=True):
    default_value: NotRequired["capo_eks.types.string.String"]
    """<p>The default value for the duration parameter.</p>"""
    constraints: NotRequired["capo_eks.types.duration_constraints.DurationConstraints"]
    """<p>The constraints for the duration parameter.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DurationParameterConfig:
    out: DurationParameterConfig = {}  # type: ignore[typeddict-item]
    if data.get("defaultValue") is not None:
        out["default_value"] = data["defaultValue"]
    if data.get("constraints") is not None:
        import capo_eks.types.duration_constraints

        out["constraints"] = capo_eks.types.duration_constraints._deserialize_json(
            data["constraints"]
        )
    return out
