"""Generated from Smithy shape ``com.amazonaws.ssoadmin#GetPermissionsBoundaryForPermissionSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.permissions_boundary


class GetPermissionsBoundaryForPermissionSetResponse(TypedDict, closed=True):
    permissions_boundary: NotRequired[
        "capo_sso_admin.types.permissions_boundary.PermissionsBoundary"
    ]
    """<p>The permissions boundary attached to the specified permission set.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> GetPermissionsBoundaryForPermissionSetResponse:
    out: GetPermissionsBoundaryForPermissionSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("PermissionsBoundary") is not None:
        import capo_sso_admin.types.permissions_boundary

        out["permissions_boundary"] = (
            capo_sso_admin.types.permissions_boundary._deserialize_aws_json_1_1(
                data["PermissionsBoundary"]
            )
        )
    return out
