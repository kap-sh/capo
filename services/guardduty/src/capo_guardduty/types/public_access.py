"""Generated from Smithy shape ``com.amazonaws.guardduty#PublicAccess``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.permission_configuration
    import capo_guardduty.types.string


class PublicAccess(TypedDict, closed=True):
    permission_configuration: NotRequired[
        "capo_guardduty.types.permission_configuration.PermissionConfiguration"
    ]
    """<p>Contains information about how permissions are configured for the S3 bucket.</p>"""
    effective_permission: NotRequired["capo_guardduty.types.string.String"]
    """<p>Describes the effective permission on this bucket after factoring all attached policies.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PublicAccess:
    out: PublicAccess = {}  # type: ignore[typeddict-item]
    if data.get("permissionConfiguration") is not None:
        import capo_guardduty.types.permission_configuration

        out["permission_configuration"] = (
            capo_guardduty.types.permission_configuration._deserialize_json(
                data["permissionConfiguration"]
            )
        )
    if data.get("effectivePermission") is not None:
        out["effective_permission"] = data["effectivePermission"]
    return out
