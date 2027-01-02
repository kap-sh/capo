"""Generated from Smithy shape ``com.amazonaws.ecs#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.string


class ListTagsForResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_ecs.types.string.String"
    """<p>The Amazon Resource Name (ARN) that identifies the resource to list the tags for. Currently, the supported resources are Amazon ECS tasks, services, task definitions, clusters, and container instances.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    return out
