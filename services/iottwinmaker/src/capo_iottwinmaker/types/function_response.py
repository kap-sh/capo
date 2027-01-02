"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#FunctionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.boolean
    import capo_iottwinmaker.types.data_connector
    import capo_iottwinmaker.types.required_properties
    import capo_iottwinmaker.types.scope


class FunctionResponse(TypedDict, closed=True):
    required_properties: NotRequired[
        "capo_iottwinmaker.types.required_properties.RequiredProperties"
    ]
    """<p>The required properties of the function.</p>"""
    scope: NotRequired["capo_iottwinmaker.types.scope.Scope"]
    """<p>The scope of the function.</p>"""
    implemented_by: NotRequired["capo_iottwinmaker.types.data_connector.DataConnector"]
    """<p>The data connector.</p>"""
    is_inherited: NotRequired["capo_iottwinmaker.types.boolean.Boolean"]
    """<p>Indicates whether this function is inherited.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FunctionResponse:
    out: FunctionResponse = {}  # type: ignore[typeddict-item]
    if data.get("requiredProperties") is not None:
        import capo_iottwinmaker.types.required_properties

        out["required_properties"] = (
            capo_iottwinmaker.types.required_properties._deserialize_json(
                data["requiredProperties"]
            )
        )
    if data.get("scope") is not None:
        out["scope"] = data["scope"]
    if data.get("implementedBy") is not None:
        import capo_iottwinmaker.types.data_connector

        out["implemented_by"] = (
            capo_iottwinmaker.types.data_connector._deserialize_json(
                data["implementedBy"]
            )
        )
    if data.get("isInherited") is not None:
        out["is_inherited"] = data["isInherited"]
    return out
