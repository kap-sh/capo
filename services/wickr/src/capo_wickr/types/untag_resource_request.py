"""Generated from Smithy shape ``com.amazonaws.wickr#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.network_resource_arn
    import capo_wickr.types.tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    arn: "capo_wickr.types.network_resource_arn.NetworkResourceArn"
    """<p>The Amazon Resource Name (ARN) of the network from which to remove tags. For example, <code>arn:aws:wickr:us-east-1:123456789012:network/12345678</code>.</p>"""
    tag_keys: "capo_wickr.types.tag_key_list.TagKeyList"
    """<p>The tag keys to remove from the network.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UntagResourceRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> UntagResourceRequest:
    out: UntagResourceRequest = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("tagKeys") is not None:
        import capo_wickr.types.tag_key_list

        out["tag_keys"] = capo_wickr.types.tag_key_list.deserialize_json(
            data["tagKeys"]
        )
    else:
        out["tag_keys"] = []
    return out
