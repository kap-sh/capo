"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#AccountPlanningInvitationPayload``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.account_customer
    import capo_partnercentral_selling.types.customer_account_arn_or_identifier
    import capo_partnercentral_selling.types.preferred_contact_window
    import capo_partnercentral_selling.types.sender_contact_list


class AccountPlanningInvitationPayload(TypedDict, closed=True):
    account_identifier: NotRequired[
        "capo_partnercentral_selling.types.customer_account_arn_or_identifier.CustomerAccountArnOrIdentifier"
    ]
    """<p>The identifier of the customer account that the plan concerns, as an Amazon Resource Name (ARN) or a customer account identifier.</p>"""
    customer: NotRequired[
        "capo_partnercentral_selling.types.account_customer.AccountCustomer"
    ]
    """<p>A caller-supplied snapshot of the customer company's identity, so that the receiver can tell which account the plan concerns even when the account isn't yet mapped to an AWS account.</p>"""
    sender_contacts: NotRequired[
        "capo_partnercentral_selling.types.sender_contact_list.SenderContactList"
    ]
    """<p>The sender's contact information for this account plan.</p>"""
    preferred_contact: NotRequired[
        "capo_partnercentral_selling.types.preferred_contact_window.PreferredContactWindow"
    ]
    """<p>When the sender prefers to be contacted about this account plan. This information is advisory.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AccountPlanningInvitationPayload) -> dict:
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
    if "sender_contacts" in value:
        import capo_partnercentral_selling.types.sender_contact_list

        out["SenderContacts"] = (
            capo_partnercentral_selling.types.sender_contact_list._serialize_aws_json_1_0(
                value["sender_contacts"]
            )
        )
    if "preferred_contact" in value:
        import capo_partnercentral_selling.types.preferred_contact_window

        out["PreferredContact"] = (
            capo_partnercentral_selling.types.preferred_contact_window._serialize_aws_json_1_0(
                value["preferred_contact"]
            )
        )
    return out


def _deserialize_aws_json_1_0(data: dict) -> AccountPlanningInvitationPayload:
    out: AccountPlanningInvitationPayload = {}  # type: ignore[typeddict-item]
    if data.get("AccountIdentifier") is not None:
        out["account_identifier"] = data["AccountIdentifier"]
    if data.get("Customer") is not None:
        import capo_partnercentral_selling.types.account_customer

        out["customer"] = (
            capo_partnercentral_selling.types.account_customer._deserialize_aws_json_1_0(
                data["Customer"]
            )
        )
    if data.get("SenderContacts") is not None:
        import capo_partnercentral_selling.types.sender_contact_list

        out["sender_contacts"] = (
            capo_partnercentral_selling.types.sender_contact_list._deserialize_aws_json_1_0(
                data["SenderContacts"]
            )
        )
    if data.get("PreferredContact") is not None:
        import capo_partnercentral_selling.types.preferred_contact_window

        out["preferred_contact"] = (
            capo_partnercentral_selling.types.preferred_contact_window._deserialize_aws_json_1_0(
                data["PreferredContact"]
            )
        )
    return out


def _redact_sensitive(value: AccountPlanningInvitationPayload) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "customer" in value:
        import capo_partnercentral_selling.types.account_customer

        out["customer"] = (
            capo_partnercentral_selling.types.account_customer._redact_sensitive(
                value["customer"]
            )
        )
    if "sender_contacts" in value:
        import capo_partnercentral_selling.types.sender_contact_list

        out["sender_contacts"] = (
            capo_partnercentral_selling.types.sender_contact_list._redact_sensitive(
                value["sender_contacts"]
            )
        )
    return out
