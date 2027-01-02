"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#CompositeComponentTypeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.boolean
    import capo_iottwinmaker.types.component_type_id


class CompositeComponentTypeResponse(TypedDict, closed=True):
    component_type_id: NotRequired[
        "capo_iottwinmaker.types.component_type_id.ComponentTypeId"
    ]
    """<p>This is the <code>componentTypeId</code> that this <code>compositeComponentType</code> refers to.</p>"""
    is_inherited: NotRequired["capo_iottwinmaker.types.boolean.Boolean"]
    """<p>This boolean indicates whether this <code>compositeComponentType</code> is inherited from its parent.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CompositeComponentTypeResponse:
    out: CompositeComponentTypeResponse = {}  # type: ignore[typeddict-item]
    if data.get("componentTypeId") is not None:
        out["component_type_id"] = data["componentTypeId"]
    if data.get("isInherited") is not None:
        out["is_inherited"] = data["isInherited"]
    return out
