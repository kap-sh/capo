"""Generated from Smithy shape ``com.amazonaws.odb#OciIamRoleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_odb.types.oci_iam_role

OciIamRoleList: TypeAlias = list["capo_odb.types.oci_iam_role.OciIamRole"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> OciIamRoleList:
    import capo_odb.types.oci_iam_role

    out: OciIamRoleList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_odb.types.oci_iam_role._deserialize_aws_json_1_0(item))
    return out
