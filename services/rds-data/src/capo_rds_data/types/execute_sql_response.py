"""Generated from Smithy shape ``com.amazonaws.rdsdata#ExecuteSqlResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds_data.types.sql_statement_results


class ExecuteSqlResponse(TypedDict, closed=True):
    sql_statement_results: NotRequired[
        "capo_rds_data.types.sql_statement_results.SqlStatementResults"
    ]
    """<p>The results of the SQL statement or statements.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExecuteSqlResponse:
    out: ExecuteSqlResponse = {}  # type: ignore[typeddict-item]
    if data.get("sqlStatementResults") is not None:
        import capo_rds_data.types.sql_statement_results

        out["sql_statement_results"] = (
            capo_rds_data.types.sql_statement_results._deserialize_json(
                data["sqlStatementResults"]
            )
        )
    return out
