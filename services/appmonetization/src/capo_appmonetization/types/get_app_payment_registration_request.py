"""Generated from Smithy shape ``com.amazonaws.appmonetization#GetAppPaymentRegistrationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.request_scope


class GetAppPaymentRegistrationRequest(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app."""
    scope: "capo_appmonetization.types.request_scope.RequestScope"
    """Required. The environment: live or sandbox."""


# --- restJson1 ser/de ---
def serialize_json(value: GetAppPaymentRegistrationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetAppPaymentRegistrationRequest:
    out: GetAppPaymentRegistrationRequest = {}  # type: ignore[typeddict-item]
    return out
