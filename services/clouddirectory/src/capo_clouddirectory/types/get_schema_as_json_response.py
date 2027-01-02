"""Generated from Smithy shape ``com.amazonaws.clouddirectory#GetSchemaAsJsonResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.schema_json_document
    import capo_clouddirectory.types.schema_name


class GetSchemaAsJsonResponse(TypedDict, closed=True):
    name: NotRequired["capo_clouddirectory.types.schema_name.SchemaName"]
    """<p>The name of the retrieved schema.</p>"""
    document: NotRequired[
        "capo_clouddirectory.types.schema_json_document.SchemaJsonDocument"
    ]
    """<p>The JSON representation of the schema document.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSchemaAsJsonResponse:
    out: GetSchemaAsJsonResponse = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Document") is not None:
        out["document"] = data["Document"]
    return out
