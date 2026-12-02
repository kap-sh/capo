"""Generated from Smithy shape ``com.amazonaws.glue#GetFormTypeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.form_type_id
    import capo_glue.types.form_type_name
    import capo_glue.types.form_type_schema
    import capo_glue.types.updated_at


class GetFormTypeResponse(TypedDict, closed=True):
    id: NotRequired["capo_glue.types.form_type_id.FormTypeId"]
    """<p>The identifier of the form type.</p>"""
    name: NotRequired["capo_glue.types.form_type_name.FormTypeName"]
    """<p>The name of the form type.</p>"""
    schema: NotRequired["capo_glue.types.form_type_schema.FormTypeSchema"]
    """<p>The Smithy IDL schema of the form type.</p>"""
    updated_at: NotRequired["capo_glue.types.updated_at.UpdatedAt"]
    """<p>The timestamp at which the form type was last updated. This value is not returned for built-in form types.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GetFormTypeResponse) -> dict:
    out: dict = {}
    if "id" in value:
        out["Id"] = value["id"]
    if "name" in value:
        out["Name"] = value["name"]
    if "schema" in value:
        out["Schema"] = value["schema"]
    if "updated_at" in value:
        import capo_glue.types.updated_at

        out["UpdatedAt"] = capo_glue.types.updated_at.serialize_aws_json_1_1(
            value["updated_at"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> GetFormTypeResponse:
    out: GetFormTypeResponse = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Schema") is not None:
        out["schema"] = data["Schema"]
    if data.get("UpdatedAt") is not None:
        import capo_glue.types.updated_at

        out["updated_at"] = capo_glue.types.updated_at.deserialize_aws_json_1_1(
            data["UpdatedAt"]
        )
    return out
