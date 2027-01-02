"""Generated from Smithy shape ``com.amazonaws.workmail#CreateImpersonationRoleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.impersonation_role_id


class CreateImpersonationRoleResponse(TypedDict, closed=True):
    impersonation_role_id: NotRequired[
        "capo_workmail.types.impersonation_role_id.ImpersonationRoleId"
    ]
    """<p>The new impersonation role ID.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateImpersonationRoleResponse:
    out: CreateImpersonationRoleResponse = {}  # type: ignore[typeddict-item]
    if data.get("ImpersonationRoleId") is not None:
        out["impersonation_role_id"] = data["ImpersonationRoleId"]
    return out
