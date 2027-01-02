"""Generated from Smithy shape ``com.amazonaws.appmonetization#CreateOneTimeCheckoutSessionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.checkout_item_list
    import capo_appmonetization.types.client_token
    import capo_appmonetization.types.request_scope
    import capo_appmonetization.types.url
    import capo_appmonetization.types.user_id


class CreateOneTimeCheckoutSessionRequest(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app the purchase is for."""
    user_id: "capo_appmonetization.types.user_id.UserId"
    """The ID of the end user making the purchase. Do not include personally identifiable or otherwise sensitive data in this value."""
    items: "capo_appmonetization.types.checkout_item_list.CheckoutItemList"
    """The purchasables to buy. Each line is a usage pack or add-on and the number of units to buy."""
    return_url: "capo_appmonetization.types.url.Url"
    """The URL the buyer's browser is sent to after they complete payment at checkout (the checkout page's success-redirect target). A one-time purchase always requires payment, so there is no cancel-redirect field on this operation."""
    client_token: NotRequired["capo_appmonetization.types.client_token.ClientToken"]
    """A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request but does not return an error."""
    scope: "capo_appmonetization.types.request_scope.RequestScope"
    """Required. The environment: live or sandbox."""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateOneTimeCheckoutSessionRequest) -> dict:
    out: dict = {}
    import capo_appmonetization.types.checkout_item_list

    out["items"] = capo_appmonetization.types.checkout_item_list._serialize_json(
        value["items"]
    )
    out["returnUrl"] = value["return_url"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out
