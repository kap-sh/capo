"""Generated from Smithy shape ``com.amazonaws.appmonetization#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.tag_key_list
    import capo_appmonetization.types.taggable_resource_arn


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_appmonetization.types.taggable_resource_arn.TaggableResourceArn"
    """ARN of the app, pricing plan, billing metric or one-time price to remove tags from."""
    tag_keys: "capo_appmonetization.types.tag_key_list.TagKeyList"
    """Keys of the tags to remove. A key that is not on the resource is ignored."""


# --- restJson1 ser/de ---
def serialize_json(value: UntagResourceRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> UntagResourceRequest:
    out: UntagResourceRequest = {}  # type: ignore[typeddict-item]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    else:
        out["resource_arn"] = ""
    if data.get("tagKeys") is not None:
        import capo_appmonetization.types.tag_key_list

        out["tag_keys"] = capo_appmonetization.types.tag_key_list.deserialize_json(
            data["tagKeys"]
        )
    else:
        out["tag_keys"] = []
    return out
