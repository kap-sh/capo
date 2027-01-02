"""Generated from Smithy shape ``com.amazonaws.amplifygen3#EnvironmentPermissionsConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.environment_role_arn
    import capo_amplifygen3.types.environment_role_permission_mode


class EnvironmentPermissionsConfigRequest(TypedDict, closed=True):
    execution_role_arn: "capo_amplifygen3.types.environment_role_arn.EnvironmentRoleArn"
    """<p>The Amazon Resource Name (ARN) of the IAM role for the environment.</p>"""
    permission_mode: NotRequired[
        "capo_amplifygen3.types.environment_role_permission_mode.EnvironmentRolePermissionMode"
    ]
    """<p>The permission mode for the environment's IAM role. The default is SCOPED.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EnvironmentPermissionsConfigRequest) -> dict:
    out: dict = {}
    out["ExecutionRoleArn"] = value["execution_role_arn"]
    if "permission_mode" in value:
        import capo_amplifygen3.types.environment_role_permission_mode

        out["PermissionMode"] = (
            capo_amplifygen3.types.environment_role_permission_mode._serialize_json(
                value["permission_mode"]
            )
        )
    return out
