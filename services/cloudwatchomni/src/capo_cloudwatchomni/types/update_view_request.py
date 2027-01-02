"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#UpdateViewRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.view_definition
    import capo_cloudwatchomni.types.view_description
    import capo_cloudwatchomni.types.view_name


class UpdateViewRequest(TypedDict, closed=True):
    name: "capo_cloudwatchomni.types.view_name.ViewName"
    """The name of the view to update."""
    definition: NotRequired["capo_cloudwatchomni.types.view_definition.ViewDefinition"]
    """The new SQL query that defines the view. Omit to leave unchanged."""
    description: NotRequired[
        "capo_cloudwatchomni.types.view_description.ViewDescription"
    ]
    """The new description of the view. Omit to leave unchanged."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateViewRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "definition" in value:
        out["definition"] = value["definition"]
    if "description" in value:
        out["description"] = value["description"]
    return out
