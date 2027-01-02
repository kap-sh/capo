"""Generated from Smithy shape ``com.amazonaws.glue#DeleteCustomEntityTypeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.name_string


class DeleteCustomEntityTypeRequest(TypedDict, closed=True):
    name: "capo_glue.types.name_string.NameString"
    """<p>The name of the custom pattern that you want to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteCustomEntityTypeRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    return out
