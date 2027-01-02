"""Generated from Smithy shape ``com.amazonaws.fis#ActionParameter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.action_parameter_description
    import capo_fis.types.action_parameter_required


class ActionParameter(TypedDict, closed=True):
    description: NotRequired[
        "capo_fis.types.action_parameter_description.ActionParameterDescription"
    ]
    """<p>The parameter description.</p>"""
    required: NotRequired[
        "capo_fis.types.action_parameter_required.ActionParameterRequired"
    ]
    """<p>Indicates whether the parameter is required.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ActionParameter:
    out: ActionParameter = {}  # type: ignore[typeddict-item]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("required") is not None:
        out["required"] = data["required"]
    return out
