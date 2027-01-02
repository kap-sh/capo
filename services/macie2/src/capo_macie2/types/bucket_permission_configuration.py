"""Generated from Smithy shape ``com.amazonaws.macie2#BucketPermissionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.account_level_permissions
    import capo_macie2.types.bucket_level_permissions


class BucketPermissionConfiguration(TypedDict, closed=True):
    account_level_permissions: NotRequired[
        "capo_macie2.types.account_level_permissions.AccountLevelPermissions"
    ]
    """<p>The account-level permissions settings that apply to the bucket.</p>"""
    bucket_level_permissions: NotRequired[
        "capo_macie2.types.bucket_level_permissions.BucketLevelPermissions"
    ]
    """<p>The bucket-level permissions settings for the bucket.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BucketPermissionConfiguration:
    out: BucketPermissionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("accountLevelPermissions") is not None:
        import capo_macie2.types.account_level_permissions

        out["account_level_permissions"] = (
            capo_macie2.types.account_level_permissions._deserialize_json(
                data["accountLevelPermissions"]
            )
        )
    if data.get("bucketLevelPermissions") is not None:
        import capo_macie2.types.bucket_level_permissions

        out["bucket_level_permissions"] = (
            capo_macie2.types.bucket_level_permissions._deserialize_json(
                data["bucketLevelPermissions"]
            )
        )
    return out
