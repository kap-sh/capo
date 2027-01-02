"""Generated from Smithy shape ``com.amazonaws.fis#TargetResourceTypeParameter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.target_resource_type_parameter_description
    import capo_fis.types.target_resource_type_parameter_required


class TargetResourceTypeParameter(TypedDict, closed=True):
    description: NotRequired[
        "capo_fis.types.target_resource_type_parameter_description.TargetResourceTypeParameterDescription"
    ]
    """<p>A description of the parameter.</p>"""
    required: NotRequired[
        "capo_fis.types.target_resource_type_parameter_required.TargetResourceTypeParameterRequired"
    ]
    """<p>Indicates whether the parameter is required.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TargetResourceTypeParameter:
    out: TargetResourceTypeParameter = {}  # type: ignore[typeddict-item]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("required") is not None:
        out["required"] = data["required"]
    return out
