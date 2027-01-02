"""Generated from Smithy shape ``com.amazonaws.cognitosync#DescribeIdentityUsageResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_sync.types.identity_usage


class DescribeIdentityUsageResponse(TypedDict, closed=True):
    identity_usage: NotRequired["capo_cognito_sync.types.identity_usage.IdentityUsage"]
    """Usage information for the identity."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeIdentityUsageResponse:
    out: DescribeIdentityUsageResponse = {}  # type: ignore[typeddict-item]
    if data.get("IdentityUsage") is not None:
        import capo_cognito_sync.types.identity_usage

        out["identity_usage"] = (
            capo_cognito_sync.types.identity_usage._deserialize_json(
                data["IdentityUsage"]
            )
        )
    return out
