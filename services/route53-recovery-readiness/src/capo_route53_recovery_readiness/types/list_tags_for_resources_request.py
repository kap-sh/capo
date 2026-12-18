"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#ListTagsForResourcesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.__string


class ListTagsForResourcesRequest(TypedDict, closed=True):
    resource_arn: "capo_route53_recovery_readiness.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) for a resource.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListTagsForResourcesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListTagsForResourcesRequest:
    out: ListTagsForResourcesRequest = {}  # type: ignore[typeddict-item]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    else:
        out["resource_arn"] = ""
    return out
