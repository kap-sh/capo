"""Generated from Smithy shape ``com.amazonaws.licensemanagerusersubscriptions#ServerSettings``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_license_manager_user_subscriptions.errors import (
    SerializationError,
)
from capo_license_manager_user_subscriptions.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_license_manager_user_subscriptions.types.rds_sal_settings


class ServerSettingsRdsSalSettingsMember(TypedDict, closed=True):
    RdsSalSettings: (
        "capo_license_manager_user_subscriptions.types.rds_sal_settings.RdsSalSettings"
    )


ServerSettings: TypeAlias = ServerSettingsRdsSalSettingsMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: ServerSettings) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ServerSettings: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "RdsSalSettings" in value:
        import capo_license_manager_user_subscriptions.types.rds_sal_settings

        return {
            "RdsSalSettings": capo_license_manager_user_subscriptions.types.rds_sal_settings._serialize_json(
                value["RdsSalSettings"]
            )
        }
    else:
        raise SerializationError("ServerSettings: no variant present")
