"""Generated from Smithy shape ``com.amazonaws.frauddetector#DeleteListRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.no_dash_identifier


class DeleteListRequest(TypedDict, closed=True):
    name: "capo_frauddetector.types.no_dash_identifier.noDashIdentifier"
    """<p> The name of the list to delete. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteListRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    return out
