"""Generated from Smithy shape ``com.amazonaws.glue#DeleteFormTypeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.form_type_id


class DeleteFormTypeRequest(TypedDict, closed=True):
    identifier: "capo_glue.types.form_type_id.FormTypeId"
    """<p>The identifier of the form type to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteFormTypeRequest) -> dict:
    out: dict = {}
    out["Identifier"] = value["identifier"]
    return out
