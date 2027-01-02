"""Generated from Smithy shape ``com.amazonaws.ssoadmin#DescribePermissionSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.permission_set


class DescribePermissionSetResponse(TypedDict, closed=True):
    permission_set: NotRequired["capo_sso_admin.types.permission_set.PermissionSet"]
    """<p>Describes the level of access on an Amazon Web Services account.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribePermissionSetResponse:
    out: DescribePermissionSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("PermissionSet") is not None:
        import capo_sso_admin.types.permission_set

        out["permission_set"] = (
            capo_sso_admin.types.permission_set._deserialize_aws_json_1_1(
                data["PermissionSet"]
            )
        )
    return out
