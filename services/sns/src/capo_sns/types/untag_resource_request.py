"""Generated from Smithy shape ``com.amazonaws.sns#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sns.types.amazon_resource_name
    import capo_sns.types.tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_sns.types.amazon_resource_name.AmazonResourceName"
    """<p>The ARN of the topic from which to remove tags.</p>"""
    tag_keys: "capo_sns.types.tag_key_list.TagKeyList"
    """<p>The list of tag keys to remove from the specified topic.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: UntagResourceRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}ResourceArn", str(value["resource_arn"])))
    import capo_sns.types.tag_key_list

    capo_sns.types.tag_key_list._serialize_query(
        value["tag_keys"], pairs, f"{key_prefix}TagKeys"
    )
