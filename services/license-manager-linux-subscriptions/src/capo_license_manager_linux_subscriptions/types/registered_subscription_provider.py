"""Generated from Smithy shape ``com.amazonaws.licensemanagerlinuxsubscriptions#RegisteredSubscriptionProvider``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager_linux_subscriptions.types.secret_arn
    import capo_license_manager_linux_subscriptions.types.subscription_provider_arn
    import capo_license_manager_linux_subscriptions.types.subscription_provider_source
    import capo_license_manager_linux_subscriptions.types.subscription_provider_status


class RegisteredSubscriptionProvider(TypedDict, closed=True):
    subscription_provider_arn: NotRequired[
        "capo_license_manager_linux_subscriptions.types.subscription_provider_arn.SubscriptionProviderArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the Linux subscription provider resource that you registered.</p>"""
    subscription_provider_source: NotRequired[
        "capo_license_manager_linux_subscriptions.types.subscription_provider_source.SubscriptionProviderSource"
    ]
    """<p>A supported third-party Linux subscription provider. License Manager currently supports Red Hat subscriptions.</p>"""
    secret_arn: NotRequired[
        "capo_license_manager_linux_subscriptions.types.secret_arn.SecretArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the Secrets Manager secret that stores your registered Linux subscription provider access token. For RHEL account subscriptions, this is the offline token.</p>"""
    subscription_provider_status: NotRequired[
        "capo_license_manager_linux_subscriptions.types.subscription_provider_status.SubscriptionProviderStatus"
    ]
    """<p>Indicates the status of your registered Linux subscription provider access token from the last time License Manager retrieved subscription data. For RHEL account subscriptions, this is the status of the offline token.</p>"""
    subscription_provider_status_message: NotRequired["str"]
    """<p>A detailed message that's associated with your BYOL subscription provider token status.</p>"""
    last_successful_data_retrieval_time: NotRequired["str"]
    """<p>The timestamp from the last time that License Manager accessed third-party subscription data for your account from your registered Linux subscription provider.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RegisteredSubscriptionProvider:
    out: RegisteredSubscriptionProvider = {}  # type: ignore[typeddict-item]
    if data.get("SubscriptionProviderArn") is not None:
        out["subscription_provider_arn"] = data["SubscriptionProviderArn"]
    if data.get("SubscriptionProviderSource") is not None:
        out["subscription_provider_source"] = data["SubscriptionProviderSource"]
    if data.get("SecretArn") is not None:
        out["secret_arn"] = data["SecretArn"]
    if data.get("SubscriptionProviderStatus") is not None:
        out["subscription_provider_status"] = data["SubscriptionProviderStatus"]
    if data.get("SubscriptionProviderStatusMessage") is not None:
        out["subscription_provider_status_message"] = data[
            "SubscriptionProviderStatusMessage"
        ]
    if data.get("LastSuccessfulDataRetrievalTime") is not None:
        out["last_successful_data_retrieval_time"] = data[
            "LastSuccessfulDataRetrievalTime"
        ]
    return out
