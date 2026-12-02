"""Generated from Smithy shape ``com.amazonaws.appmonetization#CreateBillingPortalSessionResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.end_user_pricing_url
    import capo_appmonetization.types.session_token
    import capo_appmonetization.types.timestamp


class CreateBillingPortalSessionResponse(TypedDict, closed=True):
    billing_portal_url: (
        "capo_appmonetization.types.end_user_pricing_url.EndUserPricingUrl"
    )
    """The URL of the billing portal page to redirect the end user's browser to. The URL carries a short-lived session token or a single-use link in its fragment. The link works once, until expiresAt or the end of the session if sooner."""
    session_token: NotRequired["capo_appmonetization.types.session_token.SessionToken"]
    """The billing portal session token carried in the fragment of billingPortalUrl. Absent when billingPortalUrl carries a single-use link instead."""
    expires_at: "capo_appmonetization.types.timestamp.Timestamp"
    """The time when the single-use link in `billingPortalUrl` expires, 10 minutes after it was created. After this time the URL no longer works and you must create a new session."""
    manage_token: NotRequired["capo_appmonetization.types.session_token.SessionToken"]
    """A short-lived token that authorizes updates to the buyer profile from the billing portal. Returned only with sessionToken."""


# --- restJson1 ser/de ---
def serialize_json(value: CreateBillingPortalSessionResponse) -> dict:
    out: dict = {}
    out["billingPortalUrl"] = value["billing_portal_url"]
    if "session_token" in value:
        out["sessionToken"] = value["session_token"]
    import capo_appmonetization.types.timestamp

    out["expiresAt"] = capo_appmonetization.types.timestamp.serialize_json(
        value["expires_at"]
    )
    if "manage_token" in value:
        out["manageToken"] = value["manage_token"]
    return out


def deserialize_json(data: dict) -> CreateBillingPortalSessionResponse:
    out: CreateBillingPortalSessionResponse = {}  # type: ignore[typeddict-item]
    if data.get("billingPortalUrl") is not None:
        out["billing_portal_url"] = data["billingPortalUrl"]
    else:
        out["billing_portal_url"] = ""
    if data.get("sessionToken") is not None:
        out["session_token"] = data["sessionToken"]
    if data.get("expiresAt") is not None:
        import capo_appmonetization.types.timestamp

        out["expires_at"] = capo_appmonetization.types.timestamp.deserialize_json(
            data["expiresAt"]
        )
    else:
        import datetime

        out["expires_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("manageToken") is not None:
        out["manage_token"] = data["manageToken"]
    return out


def redact_sensitive(value: CreateBillingPortalSessionResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "billing_portal_url" in value:
        out["billing_portal_url"] = "*** Sensitive Data Redacted ***"
    if "session_token" in value:
        out["session_token"] = "*** Sensitive Data Redacted ***"
    if "manage_token" in value:
        out["manage_token"] = "*** Sensitive Data Redacted ***"
    return out
