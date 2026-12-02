"""Generated from Smithy shape ``com.amazonaws.appmonetization#CreateAppPaymentRegistrationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.timestamp
    import capo_appmonetization.types.url


class CreateAppPaymentRegistrationResponse(TypedDict, closed=True):
    registration_url: "capo_appmonetization.types.url.Url"
    """The hosted URL the seller opens to finish entering payment and tax details."""
    expires_at: "capo_appmonetization.types.timestamp.Timestamp"
    """The time the registration URL expires."""


# --- restJson1 ser/de ---
def serialize_json(value: CreateAppPaymentRegistrationResponse) -> dict:
    out: dict = {}
    out["registrationUrl"] = value["registration_url"]
    import capo_appmonetization.types.timestamp

    out["expiresAt"] = capo_appmonetization.types.timestamp.serialize_json(
        value["expires_at"]
    )
    return out


def deserialize_json(data: dict) -> CreateAppPaymentRegistrationResponse:
    out: CreateAppPaymentRegistrationResponse = {}  # type: ignore[typeddict-item]
    if data.get("registrationUrl") is not None:
        out["registration_url"] = data["registrationUrl"]
    else:
        out["registration_url"] = ""
    if data.get("expiresAt") is not None:
        import capo_appmonetization.types.timestamp

        out["expires_at"] = capo_appmonetization.types.timestamp.deserialize_json(
            data["expiresAt"]
        )
    else:
        import datetime

        out["expires_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
