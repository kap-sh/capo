"""Generated from Smithy shape ``com.amazonaws.partnercentralbenefits#ListBenefitsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_benefits.types.benefit_statuses
    import capo_partnercentral_benefits.types.catalog_name
    import capo_partnercentral_benefits.types.fulfillment_types
    import capo_partnercentral_benefits.types.programs


class ListBenefitsInput(TypedDict, closed=True):
    catalog: "capo_partnercentral_benefits.types.catalog_name.CatalogName"
    """<p>The catalog identifier to filter benefits by catalog.</p>"""
    programs: NotRequired["capo_partnercentral_benefits.types.programs.Programs"]
    """<p>Filter benefits by specific AWS partner programs.</p>"""
    fulfillment_types: NotRequired[
        "capo_partnercentral_benefits.types.fulfillment_types.FulfillmentTypes"
    ]
    """<p>Filter benefits by specific fulfillment types.</p>"""
    status: NotRequired[
        "capo_partnercentral_benefits.types.benefit_statuses.BenefitStatuses"
    ]
    """<p>Filter benefits by their current status.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of benefits to return in a single response.</p>"""
    next_token: NotRequired["str"]
    """<p>A pagination token to retrieve the next set of results from a previous request.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListBenefitsInput) -> dict:
    out: dict = {}
    out["Catalog"] = value["catalog"]
    if "programs" in value:
        import capo_partnercentral_benefits.types.programs

        out["Programs"] = (
            capo_partnercentral_benefits.types.programs._serialize_aws_json_1_0(
                value["programs"]
            )
        )
    if "fulfillment_types" in value:
        import capo_partnercentral_benefits.types.fulfillment_types

        out["FulfillmentTypes"] = (
            capo_partnercentral_benefits.types.fulfillment_types._serialize_aws_json_1_0(
                value["fulfillment_types"]
            )
        )
    if "status" in value:
        import capo_partnercentral_benefits.types.benefit_statuses

        out["Status"] = (
            capo_partnercentral_benefits.types.benefit_statuses._serialize_aws_json_1_0(
                value["status"]
            )
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
