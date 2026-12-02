"""Generated from Smithy shape ``com.amazonaws.glue#AssetFormInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.form_content
    import capo_glue.types.form_type_id


class AssetFormInput(TypedDict, closed=True):
    form_type_identifier: NotRequired["capo_glue.types.form_type_id.FormTypeId"]
    """<p>The identifier of the form type that defines this form's schema. This field is required.</p>"""
    content: NotRequired["capo_glue.types.form_content.FormContent"]
    """<p>The JSON content of the form, conforming to the schema of the specified form type.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AssetFormInput) -> dict:
    out: dict = {}
    if "form_type_identifier" in value:
        out["FormTypeIdentifier"] = value["form_type_identifier"]
    if "content" in value:
        out["Content"] = value["content"]
    return out


def deserialize_aws_json_1_1(data: dict) -> AssetFormInput:
    out: AssetFormInput = {}  # type: ignore[typeddict-item]
    if data.get("FormTypeIdentifier") is not None:
        out["form_type_identifier"] = data["FormTypeIdentifier"]
    if data.get("Content") is not None:
        out["content"] = data["Content"]
    return out
