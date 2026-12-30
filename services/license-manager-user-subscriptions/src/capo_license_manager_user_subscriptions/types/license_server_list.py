"""Generated from Smithy shape ``com.amazonaws.licensemanagerusersubscriptions#LicenseServerList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager_user_subscriptions.types.license_server

LicenseServerList: TypeAlias = list[
    "capo_license_manager_user_subscriptions.types.license_server.LicenseServer"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> LicenseServerList:
    import capo_license_manager_user_subscriptions.types.license_server

    out: LicenseServerList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_license_manager_user_subscriptions.types.license_server.deserialize_json(
                item
            )
        )
    return out
