"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsIamPermissionsBoundary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsIamPermissionsBoundary(TypedDict, closed=True):
    permissions_boundary_arn: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The ARN of the policy used to set the permissions boundary.</p>"""
    permissions_boundary_type: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The usage type for the permissions boundary.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsIamPermissionsBoundary) -> dict:
    out: dict = {}
    if "permissions_boundary_arn" in value:
        out["PermissionsBoundaryArn"] = value["permissions_boundary_arn"]
    if "permissions_boundary_type" in value:
        out["PermissionsBoundaryType"] = value["permissions_boundary_type"]
    return out


def _deserialize_json(data: dict) -> AwsIamPermissionsBoundary:
    out: AwsIamPermissionsBoundary = {}  # type: ignore[typeddict-item]
    if data.get("PermissionsBoundaryArn") is not None:
        out["permissions_boundary_arn"] = data["PermissionsBoundaryArn"]
    if data.get("PermissionsBoundaryType") is not None:
        out["permissions_boundary_type"] = data["PermissionsBoundaryType"]
    return out
