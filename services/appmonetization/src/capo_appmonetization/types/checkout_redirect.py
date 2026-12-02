"""Generated from Smithy shape ``com.amazonaws.appmonetization#CheckoutRedirect``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.timestamp
    import capo_appmonetization.types.url


class CheckoutRedirect(TypedDict, closed=True):
    checkout_url: "capo_appmonetization.types.url.Url"
    """An absolute HTTP or HTTPS URL the buyer's browser is redirected to in order to complete payment."""
    expires_at: "capo_appmonetization.types.timestamp.Timestamp"
    """The time when the checkout session expires."""


# --- restJson1 ser/de ---
def serialize_json(value: CheckoutRedirect) -> dict:
    out: dict = {}
    out["checkoutUrl"] = value["checkout_url"]
    import capo_appmonetization.types.timestamp

    out["expiresAt"] = capo_appmonetization.types.timestamp.serialize_json(
        value["expires_at"]
    )
    return out


def deserialize_json(data: dict) -> CheckoutRedirect:
    out: CheckoutRedirect = {}  # type: ignore[typeddict-item]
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
    return out
