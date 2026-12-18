"""Generated from Smithy shape ``com.amazonaws.cloudextensions#UntagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.arn
    import capo_cloudextensions.types.tag_key_list


class UntagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_cloudextensions.types.arn.Arn"
    """The ARN of the profile or profile entry to remove tags from."""
    tag_keys: "capo_cloudextensions.types.tag_key_list.TagKeyList"
    """The keys of the tags to remove."""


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
        import capo_cloudextensions.types.tag_key_list

        out["tag_keys"] = capo_cloudextensions.types.tag_key_list.deserialize_json(
            data["tagKeys"]
        )
    else:
        out["tag_keys"] = []
    return out
