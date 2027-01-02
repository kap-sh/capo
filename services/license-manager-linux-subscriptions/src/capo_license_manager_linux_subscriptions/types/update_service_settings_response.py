"""Generated from Smithy shape ``com.amazonaws.licensemanagerlinuxsubscriptions#UpdateServiceSettingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager_linux_subscriptions.types.linux_subscriptions_discovery
    import capo_license_manager_linux_subscriptions.types.linux_subscriptions_discovery_settings
    import capo_license_manager_linux_subscriptions.types.status
    import capo_license_manager_linux_subscriptions.types.string_list
    import capo_license_manager_linux_subscriptions.types.string_map


class UpdateServiceSettingsResponse(TypedDict, closed=True):
    linux_subscriptions_discovery: NotRequired[
        "capo_license_manager_linux_subscriptions.types.linux_subscriptions_discovery.LinuxSubscriptionsDiscovery"
    ]
    """<p>Lists if discovery has been enabled for Linux subscriptions.</p>"""
    linux_subscriptions_discovery_settings: NotRequired[
        "capo_license_manager_linux_subscriptions.types.linux_subscriptions_discovery_settings.LinuxSubscriptionsDiscoverySettings"
    ]
    """<p>The settings defined for Linux subscriptions discovery. The settings include if Organizations integration has been enabled, and which Regions data will be aggregated from.</p>"""
    status: NotRequired["capo_license_manager_linux_subscriptions.types.status.Status"]
    """<p>Indicates the status of Linux subscriptions settings being applied.</p>"""
    status_message: NotRequired[
        "capo_license_manager_linux_subscriptions.types.string_map.StringMap"
    ]
    """<p>A message which details the Linux subscriptions service settings current status.</p>"""
    home_regions: NotRequired[
        "capo_license_manager_linux_subscriptions.types.string_list.StringList"
    ]
    """<p>The Region in which License Manager displays the aggregated data for Linux subscriptions.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateServiceSettingsResponse:
    out: UpdateServiceSettingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("LinuxSubscriptionsDiscovery") is not None:
        out["linux_subscriptions_discovery"] = data["LinuxSubscriptionsDiscovery"]
    if data.get("LinuxSubscriptionsDiscoverySettings") is not None:
        import capo_license_manager_linux_subscriptions.types.linux_subscriptions_discovery_settings

        out["linux_subscriptions_discovery_settings"] = (
            capo_license_manager_linux_subscriptions.types.linux_subscriptions_discovery_settings._deserialize_json(
                data["LinuxSubscriptionsDiscoverySettings"]
            )
        )
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("StatusMessage") is not None:
        import capo_license_manager_linux_subscriptions.types.string_map

        out["status_message"] = (
            capo_license_manager_linux_subscriptions.types.string_map._deserialize_json(
                data["StatusMessage"]
            )
        )
    if data.get("HomeRegions") is not None:
        import capo_license_manager_linux_subscriptions.types.string_list

        out["home_regions"] = (
            capo_license_manager_linux_subscriptions.types.string_list._deserialize_json(
                data["HomeRegions"]
            )
        )
    return out
