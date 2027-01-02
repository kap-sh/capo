"""Generated from Smithy shape ``com.amazonaws.cloudhsm#RemoveTagsFromResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudhsm.types.string


class RemoveTagsFromResourceResponse(TypedDict, closed=True):
    status: "capo_cloudhsm.types.string.String"
    """<p>The status of the operation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RemoveTagsFromResourceResponse:
    out: RemoveTagsFromResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    else:
        out["status"] = ""
    return out
