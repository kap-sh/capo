"""Generated from Smithy shape ``com.amazonaws.licensemanagerlinuxsubscriptions#UpdateServiceSettingsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager_linux_subscriptions.types.linux_subscriptions_discovery
    import capo_license_manager_linux_subscriptions.types.linux_subscriptions_discovery_settings


class UpdateServiceSettingsRequest(TypedDict, closed=True):
    linux_subscriptions_discovery: "capo_license_manager_linux_subscriptions.types.linux_subscriptions_discovery.LinuxSubscriptionsDiscovery"
    """<p>Describes if the discovery of Linux subscriptions is enabled.</p>"""
    linux_subscriptions_discovery_settings: "capo_license_manager_linux_subscriptions.types.linux_subscriptions_discovery_settings.LinuxSubscriptionsDiscoverySettings"
    """<p>The settings defined for Linux subscriptions discovery. The settings include if Organizations integration has been enabled, and which Regions data will be aggregated from.</p>"""
    allow_update: NotRequired["bool"]
    """<p>Describes if updates are allowed to the service settings for Linux subscriptions. If you allow updates, you can aggregate Linux subscription data in more than one home Region.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateServiceSettingsRequest) -> dict:
    out: dict = {}
    out["LinuxSubscriptionsDiscovery"] = value["linux_subscriptions_discovery"]
    import capo_license_manager_linux_subscriptions.types.linux_subscriptions_discovery_settings

    out["LinuxSubscriptionsDiscoverySettings"] = (
        capo_license_manager_linux_subscriptions.types.linux_subscriptions_discovery_settings._serialize_json(
            value["linux_subscriptions_discovery_settings"]
        )
    )
    if "allow_update" in value:
        out["AllowUpdate"] = value["allow_update"]
    return out
