"""Generated from Smithy shape ``com.amazonaws.cognitosync#DescribeIdentityUsageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cognito_sync.types.identity_id
    import capo_cognito_sync.types.identity_pool_id


class DescribeIdentityUsageRequest(TypedDict, closed=True):
    identity_pool_id: "capo_cognito_sync.types.identity_pool_id.IdentityPoolId"
    """A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region."""
    identity_id: "capo_cognito_sync.types.identity_id.IdentityId"
    """A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region."""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeIdentityUsageRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeIdentityUsageRequest:
    out: DescribeIdentityUsageRequest = {}  # type: ignore[typeddict-item]
    if data.get("IdentityPoolId") is not None:
        out["identity_pool_id"] = data["IdentityPoolId"]
    else:
        out["identity_pool_id"] = ""
    if data.get("IdentityId") is not None:
        out["identity_id"] = data["IdentityId"]
    else:
        out["identity_id"] = ""
    return out
