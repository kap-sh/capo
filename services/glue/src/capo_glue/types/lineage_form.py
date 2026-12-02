"""Generated from Smithy shape ``com.amazonaws.glue#LineageForm``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.form_output_content
    import capo_glue.types.form_output_type_name


class LineageForm(TypedDict, closed=True):
    type_name: NotRequired["capo_glue.types.form_output_type_name.FormOutputTypeName"]
    """<p>The name of the metadata form type.</p>"""
    content: NotRequired["capo_glue.types.form_output_content.FormOutputContent"]
    """<p>The content of the metadata form, as a JSON string.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: LineageForm) -> dict:
    out: dict = {}
    if "type_name" in value:
        out["TypeName"] = value["type_name"]
    if "content" in value:
        out["Content"] = value["content"]
    return out


def deserialize_aws_json_1_1(data: dict) -> LineageForm:
    out: LineageForm = {}  # type: ignore[typeddict-item]
    if data.get("TypeName") is not None:
        out["type_name"] = data["TypeName"]
    if data.get("Content") is not None:
        out["content"] = data["Content"]
    return out
