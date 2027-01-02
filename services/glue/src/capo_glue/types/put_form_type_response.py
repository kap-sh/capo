"""Generated from Smithy shape ``com.amazonaws.glue#PutFormTypeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.form_type_id
    import capo_glue.types.form_type_name
    import capo_glue.types.form_type_schema


class PutFormTypeResponse(TypedDict, closed=True):
    id: NotRequired["capo_glue.types.form_type_id.FormTypeId"]
    """<p>The identifier of the form type.</p>"""
    name: NotRequired["capo_glue.types.form_type_name.FormTypeName"]
    """<p>The name of the form type.</p>"""
    schema: NotRequired["capo_glue.types.form_type_schema.FormTypeSchema"]
    """<p>The Smithy IDL schema of the form type.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutFormTypeResponse:
    out: PutFormTypeResponse = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Schema") is not None:
        out["schema"] = data["Schema"]
    return out
