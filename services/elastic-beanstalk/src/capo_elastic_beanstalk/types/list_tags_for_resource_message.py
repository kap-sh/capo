"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#ListTagsForResourceMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.resource_arn


class ListTagsForResourceMessage(TypedDict, closed=True):
    resource_arn: "capo_elastic_beanstalk.types.resource_arn.ResourceArn"
    """<p>The Amazon Resource Name (ARN) of the resouce for which a tag list is requested.</p> <p>Must be the ARN of an Elastic Beanstalk resource.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ListTagsForResourceMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}ResourceArn", str(value["resource_arn"])))
