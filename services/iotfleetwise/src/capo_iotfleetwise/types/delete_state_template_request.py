"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#DeleteStateTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iotfleetwise.types.resource_identifier


class DeleteStateTemplateRequest(TypedDict, closed=True):
    identifier: "capo_iotfleetwise.types.resource_identifier.ResourceIdentifier"
    """<p>The unique ID of the state template.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DeleteStateTemplateRequest) -> dict:
    out: dict = {}
    out["identifier"] = value["identifier"]
    return out
