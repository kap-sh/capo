"""Generated from Smithy shape ``com.amazonaws.licensemanagerusersubscriptions#StartProductSubscriptionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_license_manager_user_subscriptions.errors import DeserializationError

if TYPE_CHECKING:
    import capo_license_manager_user_subscriptions.types.product_user_summary


class StartProductSubscriptionResponse(TypedDict, closed=True):
    product_user_summary: "capo_license_manager_user_subscriptions.types.product_user_summary.ProductUserSummary"
    """<p>Metadata that describes the start product subscription operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartProductSubscriptionResponse:
    out: StartProductSubscriptionResponse = {}  # type: ignore[typeddict-item]
    if data.get("ProductUserSummary") is not None:
        import capo_license_manager_user_subscriptions.types.product_user_summary

        out["product_user_summary"] = (
            capo_license_manager_user_subscriptions.types.product_user_summary._deserialize_json(
                data["ProductUserSummary"]
            )
        )
    else:
        raise DeserializationError(
            "StartProductSubscriptionResponse.product_user_summary required"
        )
    return out
