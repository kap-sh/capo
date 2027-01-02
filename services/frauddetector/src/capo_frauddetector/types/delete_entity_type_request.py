"""Generated from Smithy shape ``com.amazonaws.frauddetector#DeleteEntityTypeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.identifier


class DeleteEntityTypeRequest(TypedDict, closed=True):
    name: "capo_frauddetector.types.identifier.identifier"
    """<p>The name of the entity type to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteEntityTypeRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    return out
