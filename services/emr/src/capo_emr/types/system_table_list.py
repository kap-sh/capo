"""Generated from Smithy shape ``com.amazonaws.emr#SystemTableList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.system_table

SystemTableList: TypeAlias = list["capo_emr.types.system_table.SystemTable"]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SystemTableList) -> list:
    import capo_emr.types.system_table

    out: list = []
    for item in value:
        out.append(capo_emr.types.system_table.serialize_aws_json_1_1(item))
    return out


def deserialize_aws_json_1_1(data: list) -> SystemTableList:
    import capo_emr.types.system_table

    out: SystemTableList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_emr.types.system_table.deserialize_aws_json_1_1(item))
    return out
