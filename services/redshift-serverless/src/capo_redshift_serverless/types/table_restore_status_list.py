"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#TableRestoreStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_redshift_serverless.types.table_restore_status

TableRestoreStatusList: TypeAlias = list[
    "capo_redshift_serverless.types.table_restore_status.TableRestoreStatus"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TableRestoreStatusList:
    import capo_redshift_serverless.types.table_restore_status

    out: TableRestoreStatusList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_redshift_serverless.types.table_restore_status._deserialize_aws_json_1_1(
                item
            )
        )
    return out
