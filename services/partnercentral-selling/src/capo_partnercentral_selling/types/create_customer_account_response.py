"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#CreateCustomerAccountResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.catalog_identifier
    import capo_partnercentral_selling.types.customer_account_arn
    import capo_partnercentral_selling.types.customer_account_id
    import capo_partnercentral_selling.types.date_time
    import capo_partnercentral_selling.types.enrichment_status
    import capo_partnercentral_selling.types.partner_account_identifier


class CreateCustomerAccountResponse(TypedDict, closed=True):
    arn: "capo_partnercentral_selling.types.customer_account_arn.CustomerAccountArn"
    """<p>The Amazon Resource Name (ARN) of the customer account.</p>"""
    id: "capo_partnercentral_selling.types.customer_account_id.CustomerAccountId"
    """<p>The unique identifier of the customer account.</p>"""
    status: "capo_partnercentral_selling.types.enrichment_status.EnrichmentStatus"
    """<p>The enrichment status of the new customer account. A new account starts as <code>PENDING</code>.</p>"""
    catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier"
    """<p>The catalog that the customer account belongs to.</p>"""
    partner_account_identifier: NotRequired[
        "capo_partnercentral_selling.types.partner_account_identifier.PartnerAccountIdentifier"
    ]
    """<p>Your own identifier for the customer account, if you provided one.</p>"""
    created_date: "capo_partnercentral_selling.types.date_time.DateTime"
    """<p>The date and time when the customer account was created.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: CreateCustomerAccountResponse) -> dict:
    out: dict = {}
    out["Arn"] = value["arn"]
    out["Id"] = value["id"]
    import capo_partnercentral_selling.types.enrichment_status

    out["Status"] = (
        capo_partnercentral_selling.types.enrichment_status.serialize_aws_json_1_0(
            value["status"]
        )
    )
    out["Catalog"] = value["catalog"]
    if "partner_account_identifier" in value:
        out["PartnerAccountIdentifier"] = value["partner_account_identifier"]
    import capo_partnercentral_selling.types.date_time

    out["CreatedDate"] = (
        capo_partnercentral_selling.types.date_time.serialize_aws_json_1_0(
            value["created_date"]
        )
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> CreateCustomerAccountResponse:
    out: CreateCustomerAccountResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("Status") is not None:
        import capo_partnercentral_selling.types.enrichment_status

        out["status"] = (
            capo_partnercentral_selling.types.enrichment_status.deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_partnercentral_selling.types.enrichment_status.EnrichmentStatus", ""
        )
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    else:
        out["catalog"] = ""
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
    return out
