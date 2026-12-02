"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#CustomerAccountSummary``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_partnercentral_selling.errors import DeserializationError

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.aws_enrichment_summary
    import capo_partnercentral_selling.types.catalog_identifier
    import capo_partnercentral_selling.types.customer_account_arn
    import capo_partnercentral_selling.types.customer_account_details_summary
    import capo_partnercentral_selling.types.customer_account_id
    import capo_partnercentral_selling.types.date_time
    import capo_partnercentral_selling.types.enrichment_status
    import capo_partnercentral_selling.types.partner_account_identifier


class CustomerAccountSummary(TypedDict, closed=True):
    arn: "capo_partnercentral_selling.types.customer_account_arn.CustomerAccountArn"
    """<p>The Amazon Resource Name (ARN) of the customer account.</p>"""
    id: "capo_partnercentral_selling.types.customer_account_id.CustomerAccountId"
    """<p>The unique identifier of the customer account.</p>"""
    catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier"
    """<p>The catalog that the customer account belongs to.</p>"""
    enrichment_status: (
        "capo_partnercentral_selling.types.enrichment_status.EnrichmentStatus"
    )
    """<p>The enrichment status of the customer account.</p>"""
    partner_account_identifier: NotRequired[
        "capo_partnercentral_selling.types.partner_account_identifier.PartnerAccountIdentifier"
    ]
    """<p>Your own identifier for the customer account, if you provided one.</p>"""
    created_date: "capo_partnercentral_selling.types.date_time.DateTime"
    """<p>The date and time when the customer account was created.</p>"""
    last_modified_date: "capo_partnercentral_selling.types.date_time.DateTime"
    """<p>The date and time when the customer account was last modified.</p>"""
    customer_account: "capo_partnercentral_selling.types.customer_account_details_summary.CustomerAccountDetailsSummary"
    """<p>A summary of the details of the customer that you provided.</p>"""
    aws_enrichment: NotRequired[
        "capo_partnercentral_selling.types.aws_enrichment_summary.AwsEnrichmentSummary"
    ]
    """<p>A summary of the enrichment information that AWS provides about the customer. Present only when <code>EnrichmentStatus</code> is <code>ENRICHED</code>.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: CustomerAccountSummary) -> dict:
    out: dict = {}
    out["Arn"] = value["arn"]
    out["Id"] = value["id"]
    out["Catalog"] = value["catalog"]
    import capo_partnercentral_selling.types.enrichment_status

    out["EnrichmentStatus"] = (
        capo_partnercentral_selling.types.enrichment_status.serialize_aws_json_1_0(
            value["enrichment_status"]
        )
    )
    if "partner_account_identifier" in value:
        out["PartnerAccountIdentifier"] = value["partner_account_identifier"]
    import capo_partnercentral_selling.types.date_time

    out["CreatedDate"] = (
        capo_partnercentral_selling.types.date_time.serialize_aws_json_1_0(
            value["created_date"]
        )
    )
    import capo_partnercentral_selling.types.date_time

    out["LastModifiedDate"] = (
        capo_partnercentral_selling.types.date_time.serialize_aws_json_1_0(
            value["last_modified_date"]
        )
    )
    import capo_partnercentral_selling.types.customer_account_details_summary

    out["CustomerAccount"] = (
        capo_partnercentral_selling.types.customer_account_details_summary.serialize_aws_json_1_0(
            value["customer_account"]
        )
    )
    if "aws_enrichment" in value:
        import capo_partnercentral_selling.types.aws_enrichment_summary

        out["AwsEnrichment"] = (
            capo_partnercentral_selling.types.aws_enrichment_summary.serialize_aws_json_1_0(
                value["aws_enrichment"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> CustomerAccountSummary:
    out: CustomerAccountSummary = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    else:
        out["catalog"] = ""
    if data.get("EnrichmentStatus") is not None:
        import capo_partnercentral_selling.types.enrichment_status

        out["enrichment_status"] = (
            capo_partnercentral_selling.types.enrichment_status.deserialize_aws_json_1_0(
                data["EnrichmentStatus"]
            )
        )
    else:
        import typing

        out["enrichment_status"] = typing.cast(
            "capo_partnercentral_selling.types.enrichment_status.EnrichmentStatus", ""
        )
    if data.get("PartnerAccountIdentifier") is not None:
        out["partner_account_identifier"] = data["PartnerAccountIdentifier"]
    if data.get("CreatedDate") is not None:
        import capo_partnercentral_selling.types.date_time

        out["created_date"] = (
            capo_partnercentral_selling.types.date_time.deserialize_aws_json_1_0(
                data["CreatedDate"]
            )
        )
    else:
        import datetime

        out["created_date"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("LastModifiedDate") is not None:
        import capo_partnercentral_selling.types.date_time

        out["last_modified_date"] = (
            capo_partnercentral_selling.types.date_time.deserialize_aws_json_1_0(
                data["LastModifiedDate"]
            )
        )
    else:
        import datetime

        out["last_modified_date"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("CustomerAccount") is not None:
        import capo_partnercentral_selling.types.customer_account_details_summary

        out["customer_account"] = (
            capo_partnercentral_selling.types.customer_account_details_summary.deserialize_aws_json_1_0(
                data["CustomerAccount"]
            )
        )
    else:
        raise DeserializationError("CustomerAccountSummary.customer_account required")
    if data.get("AwsEnrichment") is not None:
        import capo_partnercentral_selling.types.aws_enrichment_summary

        out["aws_enrichment"] = (
            capo_partnercentral_selling.types.aws_enrichment_summary.deserialize_aws_json_1_0(
                data["AwsEnrichment"]
            )
        )
    return out


def redact_sensitive(value: CustomerAccountSummary) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "customer_account" in value:
        import capo_partnercentral_selling.types.customer_account_details_summary

        out["customer_account"] = (
            capo_partnercentral_selling.types.customer_account_details_summary.redact_sensitive(
                value["customer_account"]
            )
        )
    return out
