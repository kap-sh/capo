"""Generated from Smithy shape ``com.amazonaws.cognitosync#DescribeIdentityPoolUsageResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_sync.types.identity_pool_usage


class DescribeIdentityPoolUsageResponse(TypedDict, closed=True):
    identity_pool_usage: NotRequired[
        "capo_cognito_sync.types.identity_pool_usage.IdentityPoolUsage"
    ]
    """Information about the usage of the identity pool."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeIdentityPoolUsageResponse:
    out: DescribeIdentityPoolUsageResponse = {}  # type: ignore[typeddict-item]
    if data.get("IdentityPoolUsage") is not None:
        import capo_cognito_sync.types.identity_pool_usage

        out["identity_pool_usage"] = (
            capo_cognito_sync.types.identity_pool_usage._deserialize_json(
                data["IdentityPoolUsage"]
            )
        )
    return out
