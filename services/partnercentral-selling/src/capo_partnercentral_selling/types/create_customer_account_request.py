"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#CreateCustomerAccountRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_partnercentral_selling.errors import DeserializationError

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.catalog_identifier
    import capo_partnercentral_selling.types.client_token
    import capo_partnercentral_selling.types.customer_account_data
    import capo_partnercentral_selling.types.customer_account_tag_list
    import capo_partnercentral_selling.types.partner_account_identifier


class CreateCustomerAccountRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier"
    """<p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>"""
    account: (
        "capo_partnercentral_selling.types.customer_account_data.CustomerAccountData"
    )
    """<p>Specifies the details of the customer, such as the company name, website, and address. AWS uses these details to match the account to a customer.</p>"""
    partner_account_identifier: NotRequired[
        "capo_partnercentral_selling.types.partner_account_identifier.PartnerAccountIdentifier"
    ]
    """<p>Specifies your own identifier for the customer account, such as the account ID in your CRM system. Use it to correlate the customer account with your records.</p>"""
    tags: NotRequired[
        "capo_partnercentral_selling.types.customer_account_tag_list.CustomerAccountTagList"
    ]
    """<p>Specifies the tags to add to the customer account. Each tag is a key-value pair.</p>"""
    client_token: NotRequired[
        "capo_partnercentral_selling.types.client_token.ClientToken"
    ]
    """<p>Specifies a unique, case-sensitive identifier that you provide to make the request idempotent. If you retry a request with the same token, the operation returns the result of the original request instead of creating another customer account.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: CreateCustomerAccountRequest) -> dict:
    out: dict = {}
    out["Catalog"] = value["catalog"]
    import capo_partnercentral_selling.types.customer_account_data

    out["Account"] = (
        capo_partnercentral_selling.types.customer_account_data.serialize_aws_json_1_0(
            value["account"]
        )
    )
    if "partner_account_identifier" in value:
        out["PartnerAccountIdentifier"] = value["partner_account_identifier"]
    if "tags" in value:
        import capo_partnercentral_selling.types.customer_account_tag_list

        out["Tags"] = (
            capo_partnercentral_selling.types.customer_account_tag_list.serialize_aws_json_1_0(
                value["tags"]
            )
        )
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    return out


def deserialize_aws_json_1_0(data: dict) -> CreateCustomerAccountRequest:
    out: CreateCustomerAccountRequest = {}  # type: ignore[typeddict-item]
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    else:
        out["catalog"] = ""
    if data.get("Account") is not None:
        import capo_partnercentral_selling.types.customer_account_data

        out["account"] = (
            capo_partnercentral_selling.types.customer_account_data.deserialize_aws_json_1_0(
                data["Account"]
            )
        )
    else:
        raise DeserializationError("CreateCustomerAccountRequest.account required")
    if data.get("PartnerAccountIdentifier") is not None:
        out["partner_account_identifier"] = data["PartnerAccountIdentifier"]
    if data.get("Tags") is not None:
        import capo_partnercentral_selling.types.customer_account_tag_list

        out["tags"] = (
            capo_partnercentral_selling.types.customer_account_tag_list.deserialize_aws_json_1_0(
                data["Tags"]
            )
        )
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    return out


def redact_sensitive(value: CreateCustomerAccountRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "account" in value:
        import capo_partnercentral_selling.types.customer_account_data

        out["account"] = (
            capo_partnercentral_selling.types.customer_account_data.redact_sensitive(
                value["account"]
            )
        )
    return out
