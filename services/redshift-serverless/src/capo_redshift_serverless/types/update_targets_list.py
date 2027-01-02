"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#UpdateTargetsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_redshift_serverless.types.update_target

UpdateTargetsList: TypeAlias = list[
    "capo_redshift_serverless.types.update_target.UpdateTarget"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> UpdateTargetsList:
    import capo_redshift_serverless.types.update_target

    out: UpdateTargetsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_redshift_serverless.types.update_target._deserialize_aws_json_1_1(item)
        )
    return out
