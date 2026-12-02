"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#AwsEnrichmentSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.aws_enrichment_customer_summary
    import capo_partnercentral_selling.types.aws_enrichment_insights_summary


class AwsEnrichmentSummary(TypedDict, closed=True):
    customer: NotRequired[
        "capo_partnercentral_selling.types.aws_enrichment_customer_summary.AwsEnrichmentCustomerSummary"
    ]
    """<p>Information about the customer that AWS provides.</p>"""
    insights: NotRequired[
        "capo_partnercentral_selling.types.aws_enrichment_insights_summary.AwsEnrichmentInsightsSummary"
    ]
    """<p>Insights that AWS computes for the customer.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: AwsEnrichmentSummary) -> dict:
    out: dict = {}
    if "customer" in value:
        import capo_partnercentral_selling.types.aws_enrichment_customer_summary

        out["Customer"] = (
            capo_partnercentral_selling.types.aws_enrichment_customer_summary.serialize_aws_json_1_0(
                value["customer"]
            )
        )
    if "insights" in value:
        import capo_partnercentral_selling.types.aws_enrichment_insights_summary

        out["Insights"] = (
            capo_partnercentral_selling.types.aws_enrichment_insights_summary.serialize_aws_json_1_0(
                value["insights"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> AwsEnrichmentSummary:
    out: AwsEnrichmentSummary = {}  # type: ignore[typeddict-item]
    if data.get("Customer") is not None:
        import capo_partnercentral_selling.types.aws_enrichment_customer_summary

        out["customer"] = (
            capo_partnercentral_selling.types.aws_enrichment_customer_summary.deserialize_aws_json_1_0(
                data["Customer"]
            )
        )
    if data.get("Insights") is not None:
        import capo_partnercentral_selling.types.aws_enrichment_insights_summary

        out["insights"] = (
            capo_partnercentral_selling.types.aws_enrichment_insights_summary.deserialize_aws_json_1_0(
                data["Insights"]
            )
        )
    return out
