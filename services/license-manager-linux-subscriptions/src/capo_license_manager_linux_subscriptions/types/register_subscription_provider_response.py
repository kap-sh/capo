"""Generated from Smithy shape ``com.amazonaws.licensemanagerlinuxsubscriptions#RegisterSubscriptionProviderResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager_linux_subscriptions.types.subscription_provider_source
    import capo_license_manager_linux_subscriptions.types.subscription_provider_status


class RegisterSubscriptionProviderResponse(TypedDict, closed=True):
    subscription_provider_source: NotRequired[
        "capo_license_manager_linux_subscriptions.types.subscription_provider_source.SubscriptionProviderSource"
    ]
    """<p>The Linux subscription provider that you registered.</p>"""
    subscription_provider_arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) of the Linux subscription provider resource that you registered.</p>"""
    subscription_provider_status: NotRequired[
        "capo_license_manager_linux_subscriptions.types.subscription_provider_status.SubscriptionProviderStatus"
    ]
    """<p>Indicates the status of the registration action for the Linux subscription provider that you requested.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RegisterSubscriptionProviderResponse:
    out: RegisterSubscriptionProviderResponse = {}  # type: ignore[typeddict-item]
    if data.get("SubscriptionProviderSource") is not None:
        out["subscription_provider_source"] = data["SubscriptionProviderSource"]
    if data.get("SubscriptionProviderArn") is not None:
        out["subscription_provider_arn"] = data["SubscriptionProviderArn"]
    if data.get("SubscriptionProviderStatus") is not None:
        out["subscription_provider_status"] = data["SubscriptionProviderStatus"]
    return out
