"""Generated from Smithy shape ``com.amazonaws.licensemanagerusersubscriptions#ActiveDirectoryIdentityProvider``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager_user_subscriptions.types.active_directory_settings
    import capo_license_manager_user_subscriptions.types.active_directory_type
    import capo_license_manager_user_subscriptions.types.directory


class ActiveDirectoryIdentityProvider(TypedDict, closed=True):
    directory_id: NotRequired[
        "capo_license_manager_user_subscriptions.types.directory.Directory"
    ]
    """<p>The directory ID for an Active Directory identity provider.</p>"""
    active_directory_settings: NotRequired[
        "capo_license_manager_user_subscriptions.types.active_directory_settings.ActiveDirectorySettings"
    ]
    """<p>The <code>ActiveDirectorySettings</code> resource contains details about the Active Directory, including network access details such as domain name and IP addresses, and the credential provider for user administration.</p>"""
    active_directory_type: NotRequired[
        "capo_license_manager_user_subscriptions.types.active_directory_type.ActiveDirectoryType"
    ]
    """<p>The type of Active Directory – either a self-managed Active Directory or an Amazon Web Services Managed Active Directory.</p>"""
    is_shared_active_directory: NotRequired["bool"]
    """<p>Whether this directory is shared from an Amazon Web Services Managed Active Directory. The default value is false.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ActiveDirectoryIdentityProvider) -> dict:
    out: dict = {}
    if "directory_id" in value:
        out["DirectoryId"] = value["directory_id"]
    if "active_directory_settings" in value:
        import capo_license_manager_user_subscriptions.types.active_directory_settings

        out["ActiveDirectorySettings"] = (
            capo_license_manager_user_subscriptions.types.active_directory_settings._serialize_json(
                value["active_directory_settings"]
            )
        )
    if "active_directory_type" in value:
        out["ActiveDirectoryType"] = value["active_directory_type"]
    if "is_shared_active_directory" in value:
        out["IsSharedActiveDirectory"] = value["is_shared_active_directory"]
    return out


def _deserialize_json(data: dict) -> ActiveDirectoryIdentityProvider:
    out: ActiveDirectoryIdentityProvider = {}  # type: ignore[typeddict-item]
    if data.get("DirectoryId") is not None:
        out["directory_id"] = data["DirectoryId"]
    if data.get("ActiveDirectorySettings") is not None:
        import capo_license_manager_user_subscriptions.types.active_directory_settings

        out["active_directory_settings"] = (
            capo_license_manager_user_subscriptions.types.active_directory_settings._deserialize_json(
                data["ActiveDirectorySettings"]
            )
        )
    if data.get("ActiveDirectoryType") is not None:
        out["active_directory_type"] = data["ActiveDirectoryType"]
    if data.get("IsSharedActiveDirectory") is not None:
        out["is_shared_active_directory"] = data["IsSharedActiveDirectory"]
    return out
