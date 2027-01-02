"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#UpdateCustomerAccountRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.catalog_identifier
    import capo_partnercentral_selling.types.customer_account_arn_or_identifier
    import capo_partnercentral_selling.types.customer_account_data
    import capo_partnercentral_selling.types.date_time
    import capo_partnercentral_selling.types.partner_account_identifier


class UpdateCustomerAccountRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier"
    """<p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>"""
    identifier: "capo_partnercentral_selling.types.customer_account_arn_or_identifier.CustomerAccountArnOrIdentifier"
    """<p>Specifies the ARN or the identifier of the customer account.</p>"""
    account: (
        "capo_partnercentral_selling.types.customer_account_data.CustomerAccountData"
    )
    """<p>Specifies the complete, updated details of the customer. These details replace the existing details on the customer account.</p>"""
    partner_account_identifier: NotRequired[
        "capo_partnercentral_selling.types.partner_account_identifier.PartnerAccountIdentifier"
    ]
    """<p>Specifies your own identifier for the customer account, such as the account ID in your CRM system. Use it to correlate the customer account with your records.</p>"""
    last_modified_date: "capo_partnercentral_selling.types.date_time.DateTime"
    """<p>Specifies the <code>LastModifiedDate</code> of the customer account as you last read it. If it doesn't match the current value, the request fails with a <code>ConflictException</code>.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UpdateCustomerAccountRequest) -> dict:
    out: dict = {}
    out["Catalog"] = value["catalog"]
    out["Identifier"] = value["identifier"]
    import capo_partnercentral_selling.types.customer_account_data

    out["Account"] = (
        capo_partnercentral_selling.types.customer_account_data._serialize_aws_json_1_0(
            value["account"]
        )
    )
    if "partner_account_identifier" in value:
        out["PartnerAccountIdentifier"] = value["partner_account_identifier"]
    import capo_partnercentral_selling.types.date_time

    out["LastModifiedDate"] = (
        capo_partnercentral_selling.types.date_time._serialize_aws_json_1_0(
            value["last_modified_date"]
        )
    )
    return out


def _redact_sensitive(value: UpdateCustomerAccountRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "account" in value:
        import capo_partnercentral_selling.types.customer_account_data

        out["account"] = (
            capo_partnercentral_selling.types.customer_account_data._redact_sensitive(
                value["account"]
            )
        )
    return out
