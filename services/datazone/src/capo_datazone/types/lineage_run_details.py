"""Generated from Smithy shape ``com.amazonaws.datazone#LineageRunDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.lineage_sql_query_run_details


class LineageRunDetails(TypedDict, closed=True):
    sql_query_run_details: NotRequired[
        "capo_datazone.types.lineage_sql_query_run_details.LineageSqlQueryRunDetails"
    ]
    """<p>The SQL query run details of a data lineage run.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LineageRunDetails:
    out: LineageRunDetails = {}  # type: ignore[typeddict-item]
    if data.get("sqlQueryRunDetails") is not None:
        import capo_datazone.types.lineage_sql_query_run_details

        out["sql_query_run_details"] = (
            capo_datazone.types.lineage_sql_query_run_details._deserialize_json(
                data["sqlQueryRunDetails"]
            )
        )
    return out
