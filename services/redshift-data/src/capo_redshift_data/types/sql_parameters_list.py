"""Generated from Smithy shape ``com.amazonaws.redshiftdata#SqlParametersList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_redshift_data.types.sql_parameter

SqlParametersList: TypeAlias = list[
    "capo_redshift_data.types.sql_parameter.SqlParameter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SqlParametersList) -> list:
    import capo_redshift_data.types.sql_parameter

    out: list = []
    for item in value:
        out.append(capo_redshift_data.types.sql_parameter._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> SqlParametersList:
    import capo_redshift_data.types.sql_parameter

    out: SqlParametersList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_redshift_data.types.sql_parameter._deserialize_aws_json_1_1(item)
        )
    return out
