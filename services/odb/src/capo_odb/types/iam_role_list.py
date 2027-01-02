"""Generated from Smithy shape ``com.amazonaws.odb#IamRoleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_odb.types.iam_role

IamRoleList: TypeAlias = list["capo_odb.types.iam_role.IamRole"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> IamRoleList:
    import capo_odb.types.iam_role

    out: IamRoleList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_odb.types.iam_role._deserialize_aws_json_1_0(item))
    return out
