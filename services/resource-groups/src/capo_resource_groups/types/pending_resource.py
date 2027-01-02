"""Generated from Smithy shape ``com.amazonaws.resourcegroups#PendingResource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resource_groups.types.resource_arn


class PendingResource(TypedDict, closed=True):
    resource_arn: NotRequired["capo_resource_groups.types.resource_arn.ResourceArn"]
    """<p>The Amazon resource name (ARN) of the resource that's in a pending state.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PendingResource:
    out: PendingResource = {}  # type: ignore[typeddict-item]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    return out
