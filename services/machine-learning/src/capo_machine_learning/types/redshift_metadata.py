"""Generated from Smithy shape ``com.amazonaws.machinelearning#RedshiftMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_machine_learning.types.redshift_database
    import capo_machine_learning.types.redshift_database_username
    import capo_machine_learning.types.redshift_select_sql_query


class RedshiftMetadata(TypedDict, closed=True):
    redshift_database: NotRequired[
        "capo_machine_learning.types.redshift_database.RedshiftDatabase"
    ]
    database_user_name: NotRequired[
        "capo_machine_learning.types.redshift_database_username.RedshiftDatabaseUsername"
    ]
    select_sql_query: NotRequired[
        "capo_machine_learning.types.redshift_select_sql_query.RedshiftSelectSqlQuery"
    ]
    """<p> The SQL query that is specified during <a>CreateDataSourceFromRedshift</a>. Returns only if <code>Verbose</code> is true in GetDataSourceInput. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RedshiftMetadata:
    out: RedshiftMetadata = {}  # type: ignore[typeddict-item]
    if data.get("RedshiftDatabase") is not None:
        import capo_machine_learning.types.redshift_database

        out["redshift_database"] = (
            capo_machine_learning.types.redshift_database._deserialize_aws_json_1_1(
                data["RedshiftDatabase"]
            )
        )
    if data.get("DatabaseUserName") is not None:
        out["database_user_name"] = data["DatabaseUserName"]
    if data.get("SelectSqlQuery") is not None:
        out["select_sql_query"] = data["SelectSqlQuery"]
    return out
