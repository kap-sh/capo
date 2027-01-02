"""Generated from Smithy shape ``com.amazonaws.lightsail#RelationalDatabaseParameterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.relational_database_parameter

RelationalDatabaseParameterList: TypeAlias = list[
    "capo_lightsail.types.relational_database_parameter.RelationalDatabaseParameter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RelationalDatabaseParameterList) -> list:
    import capo_lightsail.types.relational_database_parameter

    out: list = []
    for item in value:
        out.append(
            capo_lightsail.types.relational_database_parameter._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> RelationalDatabaseParameterList:
    import capo_lightsail.types.relational_database_parameter

    out: RelationalDatabaseParameterList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lightsail.types.relational_database_parameter._deserialize_aws_json_1_1(
                item
            )
        )
    return out
