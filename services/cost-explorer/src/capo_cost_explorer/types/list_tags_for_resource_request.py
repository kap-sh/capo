"""Generated from Smithy shape ``com.amazonaws.costexplorer#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.arn


class ListTagsForResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_cost_explorer.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the resource. For a list of supported resources, see <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_ResourceTag.html">ResourceTag</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    return out
