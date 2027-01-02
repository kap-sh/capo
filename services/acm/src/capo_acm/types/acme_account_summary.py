"""Generated from Smithy shape ``com.amazonaws.acm#AcmeAccountSummary``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_acm.types.acme_account_status
    import capo_acm.types.acme_external_account_binding_arn
    import capo_acm.types.contact_list


class AcmeAccountSummary(TypedDict, closed=True):
    account_url: NotRequired["str"]
    """<p>The URL of the ACME account.</p>"""
    public_key_thumbprint: NotRequired["str"]
    """<p>The thumbprint of the public key associated with the ACME account.</p>"""
    status: NotRequired["capo_acm.types.acme_account_status.AcmeAccountStatus"]
    """<p>The status of the ACME account.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The time at which the ACME account was created.</p>"""
    acme_external_account_binding_arn: NotRequired[
        "capo_acm.types.acme_external_account_binding_arn.AcmeExternalAccountBindingArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the external account binding associated with this ACME account.</p>"""
    contacts: NotRequired["capo_acm.types.contact_list.ContactList"]
    """<p>The contact information for the ACME account.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AcmeAccountSummary:
    out: AcmeAccountSummary = {}  # type: ignore[typeddict-item]
    if data.get("AccountUrl") is not None:
        out["account_url"] = data["AccountUrl"]
    if data.get("PublicKeyThumbprint") is not None:
        out["public_key_thumbprint"] = data["PublicKeyThumbprint"]
    if data.get("Status") is not None:
        import capo_acm.types.acme_account_status

        out["status"] = capo_acm.types.acme_account_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("CreatedAt") is not None:
        import capo_acm.types._prelude.timestamp

        out["created_at"] = capo_acm.types._prelude.timestamp._deserialize_aws_json_1_1(
            data["CreatedAt"]
        )
    if data.get("AcmeExternalAccountBindingArn") is not None:
        out["acme_external_account_binding_arn"] = data["AcmeExternalAccountBindingArn"]
    if data.get("Contacts") is not None:
        import capo_acm.types.contact_list

        out["contacts"] = capo_acm.types.contact_list._deserialize_aws_json_1_1(
            data["Contacts"]
        )
    return out


def _redact_sensitive(value: AcmeAccountSummary) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "contacts" in value:
        out["contacts"] = "*** Sensitive Data Redacted ***"
    return out
