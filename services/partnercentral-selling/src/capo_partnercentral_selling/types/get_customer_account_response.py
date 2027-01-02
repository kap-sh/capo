"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#GetCustomerAccountResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_partnercentral_selling.errors import DeserializationError

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.aws_enrichment
    import capo_partnercentral_selling.types.catalog_identifier
    import capo_partnercentral_selling.types.customer_account_arn
    import capo_partnercentral_selling.types.customer_account_data
    import capo_partnercentral_selling.types.customer_account_failure_reason
    import capo_partnercentral_selling.types.customer_account_id
    import capo_partnercentral_selling.types.date_time
    import capo_partnercentral_selling.types.enrichment_status
    import capo_partnercentral_selling.types.issue_list
    import capo_partnercentral_selling.types.partner_account_identifier
    import capo_partnercentral_selling.types.tag_list


class GetCustomerAccountResponse(TypedDict, closed=True):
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
    issues: NotRequired["capo_partnercentral_selling.types.issue_list.IssueList"]
    """<p>The issues found with the customer account. Present only when there is at least one issue.</p>"""
    aws_enrichment: NotRequired[
        "capo_partnercentral_selling.types.aws_enrichment.AwsEnrichment"
    ]
    """<p>Enrichment information that AWS provides about the customer. Present only when <code>EnrichmentStatus</code> is <code>ENRICHED</code>.</p>"""
    reason_code: NotRequired[
        "capo_partnercentral_selling.types.customer_account_failure_reason.CustomerAccountFailureReason"
    ]
    """<p>The reason that the customer account needs your action. Present only when <code>EnrichmentStatus</code> is <code>ACTION_REQUIRED</code>.</p>"""
    message: NotRequired["str"]
    """<p>A description of the problem and the steps that you can take to resolve it.</p>"""
    existing_customer_account_arn: NotRequired[
        "capo_partnercentral_selling.types.customer_account_arn.CustomerAccountArn"
    ]
    """<p>The ARN of the customer account that already maps this customer. Present only when <code>ReasonCode</code> is <code>DUPLICATE_CUSTOMER_MATCH</code>.</p>"""
    account: (
        "capo_partnercentral_selling.types.customer_account_data.CustomerAccountData"
    )
    """<p>The details of the customer that you provided.</p>"""
    tags: NotRequired["capo_partnercentral_selling.types.tag_list.TagList"]
    """<p>The tags on the customer account. This member is absent if the tags can't be retrieved, which is different from an account that has no tags.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetCustomerAccountResponse:
    out: GetCustomerAccountResponse = {}  # type: ignore[typeddict-item]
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
            capo_partnercentral_selling.types.enrichment_status._deserialize_aws_json_1_0(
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
            capo_partnercentral_selling.types.date_time._deserialize_aws_json_1_0(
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
            capo_partnercentral_selling.types.date_time._deserialize_aws_json_1_0(
                data["LastModifiedDate"]
            )
        )
    else:
        import datetime

        out["last_modified_date"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("Issues") is not None:
        import capo_partnercentral_selling.types.issue_list

        out["issues"] = (
            capo_partnercentral_selling.types.issue_list._deserialize_aws_json_1_0(
                data["Issues"]
            )
        )
    if data.get("AwsEnrichment") is not None:
        import capo_partnercentral_selling.types.aws_enrichment

        out["aws_enrichment"] = (
            capo_partnercentral_selling.types.aws_enrichment._deserialize_aws_json_1_0(
                data["AwsEnrichment"]
            )
        )
    if data.get("ReasonCode") is not None:
        import capo_partnercentral_selling.types.customer_account_failure_reason

        out["reason_code"] = (
            capo_partnercentral_selling.types.customer_account_failure_reason._deserialize_aws_json_1_0(
                data["ReasonCode"]
            )
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("ExistingCustomerAccountArn") is not None:
        out["existing_customer_account_arn"] = data["ExistingCustomerAccountArn"]
    if data.get("Account") is not None:
        import capo_partnercentral_selling.types.customer_account_data

        out["account"] = (
            capo_partnercentral_selling.types.customer_account_data._deserialize_aws_json_1_0(
                data["Account"]
            )
        )
    else:
        raise DeserializationError("GetCustomerAccountResponse.account required")
    if data.get("Tags") is not None:
        import capo_partnercentral_selling.types.tag_list

        out["tags"] = (
            capo_partnercentral_selling.types.tag_list._deserialize_aws_json_1_0(
                data["Tags"]
            )
        )
    return out


def _redact_sensitive(value: GetCustomerAccountResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "account" in value:
        import capo_partnercentral_selling.types.customer_account_data

        out["account"] = (
            capo_partnercentral_selling.types.customer_account_data._redact_sensitive(
                value["account"]
            )
        )
    return out
