"""Generated from Smithy shape ``com.amazonaws.workmail#ImpersonationRoleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workmail.types.impersonation_role

ImpersonationRoleList: TypeAlias = list[
    "capo_workmail.types.impersonation_role.ImpersonationRole"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ImpersonationRoleList:
    import capo_workmail.types.impersonation_role

    out: ImpersonationRoleList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workmail.types.impersonation_role._deserialize_aws_json_1_1(item)
        )
    return out
