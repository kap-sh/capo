"""Generated from Smithy shape ``com.amazonaws.account#AcceptPrimaryEmailUpdateRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_account.types.account_id
    import capo_account.types.otp
    import capo_account.types.primary_email_address
    import capo_account.types.requester_comment


class AcceptPrimaryEmailUpdateRequest(TypedDict, closed=True):
    account_id: NotRequired["capo_account.types.account_id.AccountId"]
    """<p>Specifies the 12-digit account ID number of the Amazon Web Services account that you want to access or modify with this operation. To use this parameter, the caller must be an identity in the <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account">organization's management account</a> or a delegated administrator account. The specified account ID must be a member account in the same organization. The organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html">all features enabled</a>, and the organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html">trusted access</a> enabled for the Account Management service, and optionally a <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin">delegated admin</a> account assigned.</p> <p>This operation can only be called from the management account or the delegated administrator account of an organization for a member account.</p> <p>The <code>AccountId</code> is optional. If you omit it, the operation applies to the calling account. Omitting <code>AccountId</code> is supported when the caller is the management account of an organization that has multi-party approval enabled.</p> <note> <p>The management account can't specify its own <code>AccountId</code>.</p> </note>"""
    primary_email: "capo_account.types.primary_email_address.PrimaryEmailAddress"
    """<p>The new primary email address for use with the specified account. This must match the <code>PrimaryEmail</code> from the <code>StartPrimaryEmailUpdate</code> API call.</p>"""
    otp: "capo_account.types.otp.Otp"
    """<p>The OTP code sent to the <code>PrimaryEmail</code> specified on the <code>StartPrimaryEmailUpdate</code> API call.</p>"""
    requester_comment: NotRequired[
        "capo_account.types.requester_comment.RequesterComment"
    ]
    """<p>An optional comment, up to 200 characters. When multi-party approval protects the account, accepting the update starts an approval session for the associated team, and the approvers see this comment with the approval request.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AcceptPrimaryEmailUpdateRequest) -> dict:
    out: dict = {}
    if "account_id" in value:
        out["AccountId"] = value["account_id"]
    out["PrimaryEmail"] = value["primary_email"]
    out["Otp"] = value["otp"]
    if "requester_comment" in value:
        out["RequesterComment"] = value["requester_comment"]
    return out


def deserialize_json(data: dict) -> AcceptPrimaryEmailUpdateRequest:
    out: AcceptPrimaryEmailUpdateRequest = {}  # type: ignore[typeddict-item]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    if data.get("PrimaryEmail") is not None:
        out["primary_email"] = data["PrimaryEmail"]
    else:
        out["primary_email"] = ""
    if data.get("Otp") is not None:
        out["otp"] = data["Otp"]
    else:
        out["otp"] = ""
    if data.get("RequesterComment") is not None:
        out["requester_comment"] = data["RequesterComment"]
    return out


def redact_sensitive(value: AcceptPrimaryEmailUpdateRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "primary_email" in value:
        out["primary_email"] = "*** Sensitive Data Redacted ***"
    if "otp" in value:
        out["otp"] = "*** Sensitive Data Redacted ***"
    if "requester_comment" in value:
        out["requester_comment"] = "*** Sensitive Data Redacted ***"
    return out
