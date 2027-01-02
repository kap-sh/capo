"""Generated from Smithy shape ``com.amazonaws.redshiftdata#SubStatementList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_redshift_data.types.sub_statement_data

SubStatementList: TypeAlias = list[
    "capo_redshift_data.types.sub_statement_data.SubStatementData"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SubStatementList:
    import capo_redshift_data.types.sub_statement_data

    out: SubStatementList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_redshift_data.types.sub_statement_data._deserialize_aws_json_1_1(item)
        )
    return out
