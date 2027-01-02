"""Generated from Smithy shape ``com.amazonaws.workmail#CreateResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.resource_id


class CreateResourceResponse(TypedDict, closed=True):
    resource_id: NotRequired["capo_workmail.types.resource_id.ResourceId"]
    """<p>The identifier of the new resource.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateResourceResponse:
    out: CreateResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourceId") is not None:
        out["resource_id"] = data["ResourceId"]
    return out
