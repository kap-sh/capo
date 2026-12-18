"""Generated from Smithy shape ``com.amazonaws.networkmonitor#UntagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_networkmonitor.types.arn
    import capo_networkmonitor.types.tag_key_list


class UntagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_networkmonitor.types.arn.Arn"
    """<p>The ARN of the monitor or probe that the tag should be removed from. </p>"""
    tag_keys: "capo_networkmonitor.types.tag_key_list.TagKeyList"
    """<p>The key-value pa</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UntagResourceInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> UntagResourceInput:
    out: UntagResourceInput = {}  # type: ignore[typeddict-item]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    else:
        out["resource_arn"] = ""
    if data.get("tagKeys") is not None:
        import capo_networkmonitor.types.tag_key_list

        out["tag_keys"] = capo_networkmonitor.types.tag_key_list.deserialize_json(
            data["tagKeys"]
        )
    else:
        out["tag_keys"] = []
    return out
