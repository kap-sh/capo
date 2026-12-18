"""Generated from Smithy shape ``com.amazonaws.wickr#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.network_resource_arn


class ListTagsForResourceRequest(TypedDict, closed=True):
    arn: "capo_wickr.types.network_resource_arn.NetworkResourceArn"
    """<p>The Amazon Resource Name (ARN) of the network whose tags you want to list. For example, <code>arn:aws:wickr:us-east-1:123456789012:network/12345678</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListTagsForResourceRequest:
    out: ListTagsForResourceRequest = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    return out
