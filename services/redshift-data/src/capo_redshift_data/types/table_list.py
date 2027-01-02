"""Generated from Smithy shape ``com.amazonaws.redshiftdata#TableList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_redshift_data.types.table_member

TableList: TypeAlias = list["capo_redshift_data.types.table_member.TableMember"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TableList:
    import capo_redshift_data.types.table_member

    out: TableList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_redshift_data.types.table_member._deserialize_aws_json_1_1(item)
        )
    return out
