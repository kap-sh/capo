"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#CustomerAccountContext``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.account_customer
    import capo_partnercentral_selling.types.customer_account_arn_or_identifier


class CustomerAccountContext(TypedDict, closed=True):
    account_identifier: NotRequired[
        "capo_partnercentral_selling.types.customer_account_arn_or_identifier.CustomerAccountArnOrIdentifier"
    ]
    """<p>The identifier of the customer account that the engagement concerns, as an Amazon Resource Name (ARN) or a customer account identifier.</p>"""
    customer: NotRequired[
        "capo_partnercentral_selling.types.account_customer.AccountCustomer"
    ]
    """<p>A snapshot of the customer company's identity for the account. On read, the service populates this from the account identifier.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CustomerAccountContext) -> dict:
    out: dict = {}
    if "account_identifier" in value:
        out["AccountIdentifier"] = value["account_identifier"]
    if "customer" in value:
        import capo_partnercentral_selling.types.account_customer

        out["Customer"] = (
            capo_partnercentral_selling.types.account_customer._serialize_aws_json_1_0(
                value["customer"]
            )
        )
    return out


def _deserialize_aws_json_1_0(data: dict) -> CustomerAccountContext:
    out: CustomerAccountContext = {}  # type: ignore[typeddict-item]
    if data.get("AccountIdentifier") is not None:
        out["account_identifier"] = data["AccountIdentifier"]
    if data.get("Customer") is not None:
        import capo_partnercentral_selling.types.account_customer

        out["customer"] = (
            capo_partnercentral_selling.types.account_customer._deserialize_aws_json_1_0(
                data["Customer"]
            )
        )
    return out


def _redact_sensitive(value: CustomerAccountContext) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "customer" in value:
        import capo_partnercentral_selling.types.account_customer

        out["customer"] = (
            capo_partnercentral_selling.types.account_customer._redact_sensitive(
                value["customer"]
            )
        )
    return out
