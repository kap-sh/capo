"""Generated from Smithy shape ``com.amazonaws.workmail#AssumeImpersonationRoleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.expires_in
    import capo_workmail.types.impersonation_token


class AssumeImpersonationRoleResponse(TypedDict, closed=True):
    token: NotRequired["capo_workmail.types.impersonation_token.ImpersonationToken"]
    """<p>The authentication token for the impersonation role.</p>"""
    expires_in: NotRequired["capo_workmail.types.expires_in.ExpiresIn"]
    """<p>The authentication token's validity, in seconds.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AssumeImpersonationRoleResponse:
    out: AssumeImpersonationRoleResponse = {}  # type: ignore[typeddict-item]
    if data.get("Token") is not None:
        out["token"] = data["Token"]
    if data.get("ExpiresIn") is not None:
        out["expires_in"] = data["ExpiresIn"]
    return out
