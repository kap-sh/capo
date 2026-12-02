"""Generated from Smithy shape ``com.amazonaws.appmonetization#CreateOneTimeCheckoutSessionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.checkout_session_id
    import capo_appmonetization.types.timestamp
    import capo_appmonetization.types.url


class CreateOneTimeCheckoutSessionResponse(TypedDict, closed=True):
    checkout_url: "capo_appmonetization.types.url.Url"
    """An absolute HTTP or HTTPS URL the buyer's browser is redirected to in order to complete payment."""
    expires_at: "capo_appmonetization.types.timestamp.Timestamp"
    """The time when the checkout session expires."""
    checkout_session_id: (
        "capo_appmonetization.types.checkout_session_id.CheckoutSessionId"
    )
    """The ID of the created checkout session."""


# --- restJson1 ser/de ---
def serialize_json(value: CreateOneTimeCheckoutSessionResponse) -> dict:
    out: dict = {}
    out["checkoutUrl"] = value["checkout_url"]
    import capo_appmonetization.types.timestamp

    out["expiresAt"] = capo_appmonetization.types.timestamp.serialize_json(
        value["expires_at"]
    )
    out["checkoutSessionId"] = value["checkout_session_id"]
    return out


def deserialize_json(data: dict) -> CreateOneTimeCheckoutSessionResponse:
    out: CreateOneTimeCheckoutSessionResponse = {}  # type: ignore[typeddict-item]
    if data.get("checkoutUrl") is not None:
        out["checkout_url"] = data["checkoutUrl"]
    else:
        out["checkout_url"] = ""
    if data.get("expiresAt") is not None:
        import capo_appmonetization.types.timestamp

        out["expires_at"] = capo_appmonetization.types.timestamp.deserialize_json(
            data["expiresAt"]
        )
    else:
        import datetime

        out["expires_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("checkoutSessionId") is not None:
        out["checkout_session_id"] = data["checkoutSessionId"]
    else:
        out["checkout_session_id"] = ""
    return out
