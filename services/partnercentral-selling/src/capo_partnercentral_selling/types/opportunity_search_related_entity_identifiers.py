"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#OpportunitySearchRelatedEntityIdentifiers``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.aws_marketplace_offer_identifiers
    import capo_partnercentral_selling.types.aws_marketplace_offer_set_identifiers
    import capo_partnercentral_selling.types.aws_marketplace_solution_identifiers
    import capo_partnercentral_selling.types.solution_identifiers


class OpportunitySearchRelatedEntityIdentifiers(TypedDict, closed=True):
    aws_marketplace_offers: NotRequired[
        "capo_partnercentral_selling.types.aws_marketplace_offer_identifiers.AwsMarketplaceOfferIdentifiers"
    ]
    """<p>The AWS Marketplace offers associated with this opportunity.</p>"""
    aws_marketplace_offer_sets: NotRequired[
        "capo_partnercentral_selling.types.aws_marketplace_offer_set_identifiers.AwsMarketplaceOfferSetIdentifiers"
    ]
    """<p>The AWS Marketplace offer sets associated with this opportunity.</p>"""
    aws_marketplace_solutions: NotRequired[
        "capo_partnercentral_selling.types.aws_marketplace_solution_identifiers.AwsMarketplaceSolutionIdentifiers"
    ]
    """<p>The AWS Marketplace solutions associated with this opportunity.</p>"""
    solutions: NotRequired[
        "capo_partnercentral_selling.types.solution_identifiers.SolutionIdentifiers"
    ]
    """<p>The proposed solutions to address the customer's business problem.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> OpportunitySearchRelatedEntityIdentifiers:
    out: OpportunitySearchRelatedEntityIdentifiers = {}  # type: ignore[typeddict-item]
    if data.get("AwsMarketplaceOffers") is not None:
        import capo_partnercentral_selling.types.aws_marketplace_offer_identifiers

        out["aws_marketplace_offers"] = (
            capo_partnercentral_selling.types.aws_marketplace_offer_identifiers._deserialize_aws_json_1_0(
                data["AwsMarketplaceOffers"]
            )
        )
    if data.get("AwsMarketplaceOfferSets") is not None:
        import capo_partnercentral_selling.types.aws_marketplace_offer_set_identifiers

        out["aws_marketplace_offer_sets"] = (
            capo_partnercentral_selling.types.aws_marketplace_offer_set_identifiers._deserialize_aws_json_1_0(
                data["AwsMarketplaceOfferSets"]
            )
        )
    if data.get("AwsMarketplaceSolutions") is not None:
        import capo_partnercentral_selling.types.aws_marketplace_solution_identifiers

        out["aws_marketplace_solutions"] = (
            capo_partnercentral_selling.types.aws_marketplace_solution_identifiers._deserialize_aws_json_1_0(
                data["AwsMarketplaceSolutions"]
            )
        )
    if data.get("Solutions") is not None:
        import capo_partnercentral_selling.types.solution_identifiers

        out["solutions"] = (
            capo_partnercentral_selling.types.solution_identifiers._deserialize_aws_json_1_0(
                data["Solutions"]
            )
        )
    return out
