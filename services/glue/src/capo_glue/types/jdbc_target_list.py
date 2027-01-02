"""Generated from Smithy shape ``com.amazonaws.glue#JdbcTargetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.jdbc_target

JdbcTargetList: TypeAlias = list["capo_glue.types.jdbc_target.JdbcTarget"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: JdbcTargetList) -> list:
    import capo_glue.types.jdbc_target

    out: list = []
    for item in value:
        out.append(capo_glue.types.jdbc_target._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> JdbcTargetList:
    import capo_glue.types.jdbc_target

    out: JdbcTargetList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.jdbc_target._deserialize_aws_json_1_1(item))
    return out
