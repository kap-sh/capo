"""Generated from Smithy shape ``com.amazonaws.costexplorer#CostCategoryResourceAssociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.arn
    import capo_cost_explorer.types.cost_category_name
    import capo_cost_explorer.types.generic_arn


class CostCategoryResourceAssociation(TypedDict, closed=True):
    resource_arn: NotRequired["capo_cost_explorer.types.generic_arn.GenericArn"]
    """<p> The unique identifier for an associated resource. For benefit level sharing, the ARN is <code>arn:aws:billing::<accountId>:benefitlevelsharing/<ri|sp>/<benefitId>/<prioritized|restricted></code> or <code>arn:aws:billing::<payerAccountId>:benefitlevelsharing/credit/<creditId></code>. For a Reserved Instance, <code><accountId></code> is the management account. For a Savings Plan, it's the account that owns the Savings Plan. For benefit group sharing, the ARN is <code>arn:aws:billing::<payerAccountId>:benefitgroupsharing/<risp|credit>/<payerAccountId></code>. </p>"""
    cost_category_name: NotRequired[
        "capo_cost_explorer.types.cost_category_name.CostCategoryName"
    ]
    cost_category_arn: NotRequired["capo_cost_explorer.types.arn.Arn"]
    """<p>The unique identifier for your cost category. </p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CostCategoryResourceAssociation) -> dict:
    out: dict = {}
    if "resource_arn" in value:
        out["ResourceArn"] = value["resource_arn"]
    if "cost_category_name" in value:
        out["CostCategoryName"] = value["cost_category_name"]
    if "cost_category_arn" in value:
        out["CostCategoryArn"] = value["cost_category_arn"]
    return out


def deserialize_aws_json_1_1(data: dict) -> CostCategoryResourceAssociation:
    out: CostCategoryResourceAssociation = {}  # type: ignore[typeddict-item]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    if data.get("CostCategoryName") is not None:
        out["cost_category_name"] = data["CostCategoryName"]
    if data.get("CostCategoryArn") is not None:
        out["cost_category_arn"] = data["CostCategoryArn"]
    return out
