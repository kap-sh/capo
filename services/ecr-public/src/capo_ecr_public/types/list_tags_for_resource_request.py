"""Generated from Smithy shape ``com.amazonaws.ecrpublic#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.arn


class ListTagsForResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_ecr_public.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) that identifies the resource to list the tags for. Currently, the supported resource is an Amazon ECR Public repository.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    return out
