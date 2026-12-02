"""Generated from Smithy shape ``com.amazonaws.emr#SystemTablesConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.system_tables_configuration

SystemTablesConfigurationList: TypeAlias = list[
    "capo_emr.types.system_tables_configuration.SystemTablesConfiguration"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SystemTablesConfigurationList) -> list:
    import capo_emr.types.system_tables_configuration

    out: list = []
    for item in value:
        out.append(
            capo_emr.types.system_tables_configuration.serialize_aws_json_1_1(item)
        )
    return out


def deserialize_aws_json_1_1(data: list) -> SystemTablesConfigurationList:
    import capo_emr.types.system_tables_configuration

    out: SystemTablesConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_emr.types.system_tables_configuration.deserialize_aws_json_1_1(item)
        )
    return out
