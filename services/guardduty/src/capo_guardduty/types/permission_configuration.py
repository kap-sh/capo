"""Generated from Smithy shape ``com.amazonaws.guardduty#PermissionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.account_level_permissions
    import capo_guardduty.types.bucket_level_permissions


class PermissionConfiguration(TypedDict, closed=True):
    bucket_level_permissions: NotRequired[
        "capo_guardduty.types.bucket_level_permissions.BucketLevelPermissions"
    ]
    """<p>Contains information about the bucket level permissions for the S3 bucket.</p>"""
    account_level_permissions: NotRequired[
        "capo_guardduty.types.account_level_permissions.AccountLevelPermissions"
    ]
    """<p>Contains information about the account level permissions on the S3 bucket.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PermissionConfiguration:
    out: PermissionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("bucketLevelPermissions") is not None:
        import capo_guardduty.types.bucket_level_permissions

        out["bucket_level_permissions"] = (
            capo_guardduty.types.bucket_level_permissions._deserialize_json(
                data["bucketLevelPermissions"]
            )
        )
    if data.get("accountLevelPermissions") is not None:
        import capo_guardduty.types.account_level_permissions

        out["account_level_permissions"] = (
            capo_guardduty.types.account_level_permissions._deserialize_json(
                data["accountLevelPermissions"]
            )
        )
    return out
