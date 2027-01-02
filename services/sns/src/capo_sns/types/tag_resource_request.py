"""Generated from Smithy shape ``com.amazonaws.sns#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sns.types.amazon_resource_name
    import capo_sns.types.tag_list


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_sns.types.amazon_resource_name.AmazonResourceName"
    """<p>The ARN of the topic to which to add tags.</p>"""
    tags: "capo_sns.types.tag_list.TagList"
    """<p>The tags to be added to the specified topic. A tag consists of a required key and an optional value.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: TagResourceRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}ResourceArn", str(value["resource_arn"])))
    import capo_sns.types.tag_list

    capo_sns.types.tag_list._serialize_query(value["tags"], pairs, f"{key_prefix}Tags")
