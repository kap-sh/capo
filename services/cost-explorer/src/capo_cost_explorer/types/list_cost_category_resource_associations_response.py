"""Generated from Smithy shape ``com.amazonaws.costexplorer#ListCostCategoryResourceAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.cost_category_resource_associations
    import capo_cost_explorer.types.next_page_token


class ListCostCategoryResourceAssociationsResponse(TypedDict, closed=True):
    cost_category_resource_associations: NotRequired[
        "capo_cost_explorer.types.cost_category_resource_associations.CostCategoryResourceAssociations"
    ]
    """<p> A reference to a cost category association that contains information on an associated resource. </p>"""
    next_token: NotRequired["capo_cost_explorer.types.next_page_token.NextPageToken"]
    """<p> The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> ListCostCategoryResourceAssociationsResponse:
    out: ListCostCategoryResourceAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("CostCategoryResourceAssociations") is not None:
        import capo_cost_explorer.types.cost_category_resource_associations

        out["cost_category_resource_associations"] = (
            capo_cost_explorer.types.cost_category_resource_associations._deserialize_aws_json_1_1(
                data["CostCategoryResourceAssociations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
