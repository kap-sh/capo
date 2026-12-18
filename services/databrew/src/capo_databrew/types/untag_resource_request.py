"""Generated from Smithy shape ``com.amazonaws.databrew#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_databrew.types.arn
    import capo_databrew.types.tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_databrew.types.arn.Arn"
    """<p>A DataBrew resource from which you want to remove a tag or tags. The value for this parameter is an Amazon Resource Name (ARN). </p>"""
    tag_keys: "capo_databrew.types.tag_key_list.TagKeyList"
    """<p>The tag keys (names) of one or more tags to be removed.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UntagResourceRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> UntagResourceRequest:
    out: UntagResourceRequest = {}  # type: ignore[typeddict-item]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    else:
        out["resource_arn"] = ""
    if data.get("TagKeys") is not None:
        import capo_databrew.types.tag_key_list

        out["tag_keys"] = capo_databrew.types.tag_key_list.deserialize_json(
            data["TagKeys"]
        )
    else:
        out["tag_keys"] = []
    return out
