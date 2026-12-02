"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ControlInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.json_document_type
    import capo_marketplace_catalog.types.resource_id


class ControlInput(TypedDict, closed=True):
    control_id: "capo_marketplace_catalog.types.resource_id.ResourceId"
    """<p>The unique identifier of the control to run.</p>"""
    input: NotRequired[
        "capo_marketplace_catalog.types.json_document_type.JsonDocumentType"
    ]
    """<p>Optional. The input for the control, as a JSON document. The fields that a control accepts depend on the control.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ControlInput) -> dict:
    out: dict = {}
    out["ControlId"] = value["control_id"]
    if "input" in value:
        out["Input"] = value["input"]
    return out


def deserialize_json(data: dict) -> ControlInput:
    out: ControlInput = {}  # type: ignore[typeddict-item]
    if data.get("ControlId") is not None:
        out["control_id"] = data["ControlId"]
    else:
        out["control_id"] = ""
    if data.get("Input") is not None:
        out["input"] = data["Input"]
    return out
