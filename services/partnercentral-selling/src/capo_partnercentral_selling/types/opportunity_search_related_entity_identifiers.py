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
def serialize_aws_json_1_0(value: OpportunitySearchRelatedEntityIdentifiers) -> dict:
    out: dict = {}
    if "aws_marketplace_offers" in value:
        import capo_partnercentral_selling.types.aws_marketplace_offer_identifiers

        out["AwsMarketplaceOffers"] = (
            capo_partnercentral_selling.types.aws_marketplace_offer_identifiers.serialize_aws_json_1_0(
                value["aws_marketplace_offers"]
            )
        )
    if "aws_marketplace_offer_sets" in value:
        import capo_partnercentral_selling.types.aws_marketplace_offer_set_identifiers

        out["AwsMarketplaceOfferSets"] = (
            capo_partnercentral_selling.types.aws_marketplace_offer_set_identifiers.serialize_aws_json_1_0(
                value["aws_marketplace_offer_sets"]
            )
        )
    if "aws_marketplace_solutions" in value:
        import capo_partnercentral_selling.types.aws_marketplace_solution_identifiers

        out["AwsMarketplaceSolutions"] = (
            capo_partnercentral_selling.types.aws_marketplace_solution_identifiers.serialize_aws_json_1_0(
                value["aws_marketplace_solutions"]
            )
        )
    if "solutions" in value:
        import capo_partnercentral_selling.types.solution_identifiers

        out["Solutions"] = (
            capo_partnercentral_selling.types.solution_identifiers.serialize_aws_json_1_0(
                value["solutions"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> OpportunitySearchRelatedEntityIdentifiers:
    out: OpportunitySearchRelatedEntityIdentifiers = {}  # type: ignore[typeddict-item]
    if data.get("AwsMarketplaceOffers") is not None:
        import capo_partnercentral_selling.types.aws_marketplace_offer_identifiers

        out["aws_marketplace_offers"] = (
            capo_partnercentral_selling.types.aws_marketplace_offer_identifiers.deserialize_aws_json_1_0(
                data["AwsMarketplaceOffers"]
            )
        )
    if data.get("AwsMarketplaceOfferSets") is not None:
        import capo_partnercentral_selling.types.aws_marketplace_offer_set_identifiers

        out["aws_marketplace_offer_sets"] = (
            capo_partnercentral_selling.types.aws_marketplace_offer_set_identifiers.deserialize_aws_json_1_0(
                data["AwsMarketplaceOfferSets"]
            )
        )
    if data.get("AwsMarketplaceSolutions") is not None:
        import capo_partnercentral_selling.types.aws_marketplace_solution_identifiers

        out["aws_marketplace_solutions"] = (
            capo_partnercentral_selling.types.aws_marketplace_solution_identifiers.deserialize_aws_json_1_0(
                data["AwsMarketplaceSolutions"]
            )
        )
    if data.get("Solutions") is not None:
        import capo_partnercentral_selling.types.solution_identifiers

        out["solutions"] = (
            capo_partnercentral_selling.types.solution_identifiers.deserialize_aws_json_1_0(
                data["Solutions"]
            )
        )
    return out
