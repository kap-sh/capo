"""Generated from Smithy shape ``com.amazonaws.appmonetization#UpdateAppPaymentRegistrationResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.app_payment_registration


class UpdateAppPaymentRegistrationResponse(TypedDict, closed=True):
    app_payment_registration: (
        "capo_appmonetization.types.app_payment_registration.AppPaymentRegistration"
    )
    """The app's updated payment registration."""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateAppPaymentRegistrationResponse) -> dict:
    out: dict = {}
    import capo_appmonetization.types.app_payment_registration

    out["appPaymentRegistration"] = (
        capo_appmonetization.types.app_payment_registration.serialize_json(
            value["app_payment_registration"]
        )
    )
    return out


def deserialize_json(data: dict) -> UpdateAppPaymentRegistrationResponse:
    out: UpdateAppPaymentRegistrationResponse = {}  # type: ignore[typeddict-item]
    if data.get("appPaymentRegistration") is not None:
        import capo_appmonetization.types.app_payment_registration

        out["app_payment_registration"] = (
            capo_appmonetization.types.app_payment_registration.deserialize_json(
                data["appPaymentRegistration"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateAppPaymentRegistrationResponse.app_payment_registration required"
        )
    return out


def redact_sensitive(value: UpdateAppPaymentRegistrationResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "app_payment_registration" in value:
        import capo_appmonetization.types.app_payment_registration

        out["app_payment_registration"] = (
            capo_appmonetization.types.app_payment_registration.redact_sensitive(
                value["app_payment_registration"]
            )
        )
    return out
