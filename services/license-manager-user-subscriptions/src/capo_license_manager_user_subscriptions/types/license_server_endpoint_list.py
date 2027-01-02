"""Generated from Smithy shape ``com.amazonaws.licensemanagerusersubscriptions#LicenseServerEndpointList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager_user_subscriptions.types.license_server_endpoint

LicenseServerEndpointList: TypeAlias = list[
    "capo_license_manager_user_subscriptions.types.license_server_endpoint.LicenseServerEndpoint"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LicenseServerEndpointList:
    import capo_license_manager_user_subscriptions.types.license_server_endpoint

    out: LicenseServerEndpointList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_license_manager_user_subscriptions.types.license_server_endpoint._deserialize_json(
                item
            )
        )
    return out
