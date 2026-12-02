"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#AwsEnrichment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.aws_enrichment_customer
    import capo_partnercentral_selling.types.aws_enrichment_insights


class AwsEnrichment(TypedDict, closed=True):
    customer: NotRequired[
        "capo_partnercentral_selling.types.aws_enrichment_customer.AwsEnrichmentCustomer"
    ]
    """<p>Information about the customer that AWS provides.</p>"""
    insights: NotRequired[
        "capo_partnercentral_selling.types.aws_enrichment_insights.AwsEnrichmentInsights"
    ]
    """<p>Insights that AWS computes for the customer.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: AwsEnrichment) -> dict:
    out: dict = {}
    if "customer" in value:
        import capo_partnercentral_selling.types.aws_enrichment_customer

        out["Customer"] = (
            capo_partnercentral_selling.types.aws_enrichment_customer.serialize_aws_json_1_0(
                value["customer"]
            )
        )
    if "insights" in value:
        import capo_partnercentral_selling.types.aws_enrichment_insights

        out["Insights"] = (
            capo_partnercentral_selling.types.aws_enrichment_insights.serialize_aws_json_1_0(
                value["insights"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> AwsEnrichment:
    out: AwsEnrichment = {}  # type: ignore[typeddict-item]
    if data.get("Customer") is not None:
        import capo_partnercentral_selling.types.aws_enrichment_customer

        out["customer"] = (
            capo_partnercentral_selling.types.aws_enrichment_customer.deserialize_aws_json_1_0(
                data["Customer"]
            )
        )
    if data.get("Insights") is not None:
        import capo_partnercentral_selling.types.aws_enrichment_insights

        out["insights"] = (
            capo_partnercentral_selling.types.aws_enrichment_insights.deserialize_aws_json_1_0(
                data["Insights"]
            )
        )
    return out
