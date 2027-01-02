"""Generated from Smithy shape ``com.amazonaws.sns#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sns.types.amazon_resource_name


class ListTagsForResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_sns.types.amazon_resource_name.AmazonResourceName"
    """<p>The ARN of the topic for which to list tags.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ListTagsForResourceRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}ResourceArn", str(value["resource_arn"])))
