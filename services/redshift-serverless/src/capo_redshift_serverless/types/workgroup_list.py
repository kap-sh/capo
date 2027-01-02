"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#WorkgroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_redshift_serverless.types.workgroup

WorkgroupList: TypeAlias = list["capo_redshift_serverless.types.workgroup.Workgroup"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> WorkgroupList:
    import capo_redshift_serverless.types.workgroup

    out: WorkgroupList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_redshift_serverless.types.workgroup._deserialize_aws_json_1_1(item)
        )
    return out
