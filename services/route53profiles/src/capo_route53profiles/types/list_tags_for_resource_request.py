"""Generated from Smithy shape ``com.amazonaws.route53profiles#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route53profiles.types.arn


class ListTagsForResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_route53profiles.types.arn.Arn"
    """<p> The Amazon Resource Name (ARN) for the resource that you want to list the tags for. </p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListTagsForResourceRequest:
    out: ListTagsForResourceRequest = {}  # type: ignore[typeddict-item]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    else:
        out["resource_arn"] = ""
    return out
