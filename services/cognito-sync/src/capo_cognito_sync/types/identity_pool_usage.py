"""Generated from Smithy shape ``com.amazonaws.cognitosync#IdentityPoolUsage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_sync.types.date
    import capo_cognito_sync.types.identity_pool_id
    import capo_cognito_sync.types.long


class IdentityPoolUsage(TypedDict, closed=True):
    identity_pool_id: NotRequired[
        "capo_cognito_sync.types.identity_pool_id.IdentityPoolId"
    ]
    """A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region."""
    sync_sessions_count: NotRequired["capo_cognito_sync.types.long.Long"]
    """Number of sync sessions for the identity pool."""
    data_storage: NotRequired["capo_cognito_sync.types.long.Long"]
    """Data storage information for the identity pool."""
    last_modified_date: NotRequired["capo_cognito_sync.types.date.Date"]
    """Date on which the identity pool was last modified."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IdentityPoolUsage:
    out: IdentityPoolUsage = {}  # type: ignore[typeddict-item]
    if data.get("IdentityPoolId") is not None:
        out["identity_pool_id"] = data["IdentityPoolId"]
    if data.get("SyncSessionsCount") is not None:
        out["sync_sessions_count"] = data["SyncSessionsCount"]
    if data.get("DataStorage") is not None:
        out["data_storage"] = data["DataStorage"]
    if data.get("LastModifiedDate") is not None:
        import capo_cognito_sync.types.date

        out["last_modified_date"] = capo_cognito_sync.types.date._deserialize_json(
            data["LastModifiedDate"]
        )
    return out
