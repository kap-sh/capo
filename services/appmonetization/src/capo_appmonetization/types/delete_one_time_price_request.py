"""Generated from Smithy shape ``com.amazonaws.appmonetization#DeleteOneTimePriceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.client_token
    import capo_appmonetization.types.one_time_price_id


class DeleteOneTimePriceRequest(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app the one-time price belongs to."""
    one_time_price_id: "capo_appmonetization.types.one_time_price_id.OneTimePriceId"
    """The ID of the one-time price to delete."""
    client_token: NotRequired["capo_appmonetization.types.client_token.ClientToken"]
    """A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request but does not return an error."""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteOneTimePriceRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteOneTimePriceRequest:
    out: DeleteOneTimePriceRequest = {}  # type: ignore[typeddict-item]
    return out
