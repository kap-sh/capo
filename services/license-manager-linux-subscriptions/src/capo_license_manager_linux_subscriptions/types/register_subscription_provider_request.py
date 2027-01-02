"""Generated from Smithy shape ``com.amazonaws.licensemanagerlinuxsubscriptions#RegisterSubscriptionProviderRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager_linux_subscriptions.types.secret_arn
    import capo_license_manager_linux_subscriptions.types.subscription_provider_source
    import capo_license_manager_linux_subscriptions.types.tags


class RegisterSubscriptionProviderRequest(TypedDict, closed=True):
    subscription_provider_source: "capo_license_manager_linux_subscriptions.types.subscription_provider_source.SubscriptionProviderSource"
    """<p>The supported Linux subscription provider to register.</p>"""
    secret_arn: "capo_license_manager_linux_subscriptions.types.secret_arn.SecretArn"
    """<p>The Amazon Resource Name (ARN) of the secret where you've stored your subscription provider's access token. For RHEL subscriptions managed through the Red Hat Subscription Manager (RHSM), the secret contains your Red Hat Offline token.</p>"""
    tags: NotRequired["capo_license_manager_linux_subscriptions.types.tags.Tags"]
    """<p>The metadata tags to assign to your registered Linux subscription provider resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RegisterSubscriptionProviderRequest) -> dict:
    out: dict = {}
    out["SubscriptionProviderSource"] = value["subscription_provider_source"]
    out["SecretArn"] = value["secret_arn"]
    if "tags" in value:
        import capo_license_manager_linux_subscriptions.types.tags

        out["Tags"] = (
            capo_license_manager_linux_subscriptions.types.tags._serialize_json(
                value["tags"]
            )
        )
    return out


def _redact_sensitive(value: RegisterSubscriptionProviderRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tags" in value:
        out["tags"] = "*** Sensitive Data Redacted ***"
    return out
