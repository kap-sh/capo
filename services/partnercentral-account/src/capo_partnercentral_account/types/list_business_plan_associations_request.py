"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#ListBusinessPlanAssociationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.association_resource_identifier
    import capo_partnercentral_account.types.business_plan_identifier
    import capo_partnercentral_account.types.catalog
    import capo_partnercentral_account.types.max_results
    import capo_partnercentral_account.types.next_token


class ListBusinessPlanAssociationsRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_account.types.catalog.Catalog"
    """<p>The catalog to list associations in. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>"""
    max_results: NotRequired["capo_partnercentral_account.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in one page. The default is 25.</p>"""
    next_token: NotRequired["capo_partnercentral_account.types.next_token.NextToken"]
    """<p>The token for the next page of results, from a previous response.</p>"""
    plan_identifier: NotRequired[
        "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier"
    ]
    """<p>The business plan, to list only that plan's associations. Specify one of the following:</p> <ul> <li> <p>The plan ID, for example <code>bp-a1b2c3d4e5f6g</code>.</p> </li> <li> <p>The plan's Amazon Resource Name (ARN). Its catalog must match <code>Catalog</code>.</p> </li> </ul>"""
    association_resource_identifier: NotRequired[
        "capo_partnercentral_account.types.association_resource_identifier.AssociationResourceIdentifier"
    ]
    """<p>The Amazon Resource Name (ARN) of an opportunity or campaign, to list only its associations.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ListBusinessPlanAssociationsRequest) -> dict:
    out: dict = {}
    out["Catalog"] = value["catalog"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "plan_identifier" in value:
        out["PlanIdentifier"] = value["plan_identifier"]
    if "association_resource_identifier" in value:
        out["AssociationResourceIdentifier"] = value["association_resource_identifier"]
    return out


def deserialize_aws_json_1_0(data: dict) -> ListBusinessPlanAssociationsRequest:
    out: ListBusinessPlanAssociationsRequest = {}  # type: ignore[typeddict-item]
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    else:
        out["catalog"] = ""
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("PlanIdentifier") is not None:
        out["plan_identifier"] = data["PlanIdentifier"]
    if data.get("AssociationResourceIdentifier") is not None:
        out["association_resource_identifier"] = data["AssociationResourceIdentifier"]
    return out
