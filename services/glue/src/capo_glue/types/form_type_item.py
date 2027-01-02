"""Generated from Smithy shape ``com.amazonaws.glue#FormTypeItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.form_type_id
    import capo_glue.types.form_type_name
    import capo_glue.types.updated_at


class FormTypeItem(TypedDict, closed=True):
    id: NotRequired["capo_glue.types.form_type_id.FormTypeId"]
    """<p>The identifier of the form type.</p>"""
    name: NotRequired["capo_glue.types.form_type_name.FormTypeName"]
    """<p>The name of the form type.</p>"""
    updated_at: NotRequired["capo_glue.types.updated_at.UpdatedAt"]
    """<p>The timestamp at which the form type was last updated. This value is not returned for built-in form types.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> FormTypeItem:
    out: FormTypeItem = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("UpdatedAt") is not None:
        import capo_glue.types.updated_at

        out["updated_at"] = capo_glue.types.updated_at._deserialize_aws_json_1_1(
            data["UpdatedAt"]
        )
    return out
