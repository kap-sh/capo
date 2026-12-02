"""Generated from Smithy shape ``com.amazonaws.appmonetization#PlanSelectionRedirect``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.end_user_pricing_url
    import capo_appmonetization.types.session_token
    import capo_appmonetization.types.timestamp


class PlanSelectionRedirect(TypedDict, closed=True):
    pricing_url: "capo_appmonetization.types.end_user_pricing_url.EndUserPricingUrl"
    """A hosted pricing page URL that carries a session token or a single-use link in its fragment. The link works once, until expiresAt or the end of the session if sooner."""
    session_token: NotRequired["capo_appmonetization.types.session_token.SessionToken"]
    """The checkout session token carried in the fragment of pricingUrl. Absent when pricingUrl carries a single-use link instead."""
    expires_at: NotRequired["capo_appmonetization.types.timestamp.Timestamp"]
    """The time when the single-use link in `pricingUrl` expires, 10 minutes after it was created."""


# --- restJson1 ser/de ---
def serialize_json(value: PlanSelectionRedirect) -> dict:
    out: dict = {}
    out["pricingUrl"] = value["pricing_url"]
    if "session_token" in value:
        out["sessionToken"] = value["session_token"]
    if "expires_at" in value:
        import capo_appmonetization.types.timestamp

        out["expiresAt"] = capo_appmonetization.types.timestamp.serialize_json(
            value["expires_at"]
        )
    return out


def deserialize_json(data: dict) -> PlanSelectionRedirect:
    out: PlanSelectionRedirect = {}  # type: ignore[typeddict-item]
    if data.get("pricingUrl") is not None:
        out["pricing_url"] = data["pricingUrl"]
    else:
        out["pricing_url"] = ""
    if data.get("sessionToken") is not None:
        out["session_token"] = data["sessionToken"]
    if data.get("expiresAt") is not None:
        import capo_appmonetization.types.timestamp

        out["expires_at"] = capo_appmonetization.types.timestamp.deserialize_json(
            data["expiresAt"]
        )
    return out


def redact_sensitive(value: PlanSelectionRedirect) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "pricing_url" in value:
        out["pricing_url"] = "*** Sensitive Data Redacted ***"
    if "session_token" in value:
        out["session_token"] = "*** Sensitive Data Redacted ***"
    return out
