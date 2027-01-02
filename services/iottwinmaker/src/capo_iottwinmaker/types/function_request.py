"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#FunctionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.data_connector
    import capo_iottwinmaker.types.required_properties
    import capo_iottwinmaker.types.scope


class FunctionRequest(TypedDict, closed=True):
    required_properties: NotRequired[
        "capo_iottwinmaker.types.required_properties.RequiredProperties"
    ]
    """<p>The required properties of the function.</p>"""
    scope: NotRequired["capo_iottwinmaker.types.scope.Scope"]
    """<p>The scope of the function.</p>"""
    implemented_by: NotRequired["capo_iottwinmaker.types.data_connector.DataConnector"]
    """<p>The data connector.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FunctionRequest) -> dict:
    out: dict = {}
    if "required_properties" in value:
        import capo_iottwinmaker.types.required_properties

        out["requiredProperties"] = (
            capo_iottwinmaker.types.required_properties._serialize_json(
                value["required_properties"]
            )
        )
    if "scope" in value:
        out["scope"] = value["scope"]
    if "implemented_by" in value:
        import capo_iottwinmaker.types.data_connector

        out["implementedBy"] = capo_iottwinmaker.types.data_connector._serialize_json(
            value["implemented_by"]
        )
    return out
