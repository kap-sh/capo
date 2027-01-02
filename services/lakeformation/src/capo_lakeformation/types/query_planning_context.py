"""Generated from Smithy shape ``com.amazonaws.lakeformation#QueryPlanningContext``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.catalog_id_string
    import capo_lakeformation.types.query_parameter_map
    import capo_lakeformation.types.query_planning_context_database_name_string
    import capo_lakeformation.types.timestamp
    import capo_lakeformation.types.transaction_id_string


class QueryPlanningContext(TypedDict, closed=True):
    catalog_id: NotRequired[
        "capo_lakeformation.types.catalog_id_string.CatalogIdString"
    ]
    """<p>The ID of the Data Catalog where the partition in question resides. If none is provided, the Amazon Web Services account ID is used by default.</p>"""
    database_name: "capo_lakeformation.types.query_planning_context_database_name_string.QueryPlanningContextDatabaseNameString"
    """<p>The database containing the table.</p>"""
    query_as_of_time: NotRequired["capo_lakeformation.types.timestamp.Timestamp"]
    """<p>The time as of when to read the table contents. If not set, the most recent transaction commit time will be used. Cannot be specified along with <code>TransactionId</code>.</p>"""
    query_parameters: NotRequired[
        "capo_lakeformation.types.query_parameter_map.QueryParameterMap"
    ]
    """<p>A map consisting of key-value pairs.</p>"""
    transaction_id: NotRequired[
        "capo_lakeformation.types.transaction_id_string.TransactionIdString"
    ]
    """<p>The transaction ID at which to read the table contents. If this transaction is not committed, the read will be treated as part of that transaction and will see its writes. If this transaction has aborted, an error will be returned. If not set, defaults to the most recent committed transaction. Cannot be specified along with <code>QueryAsOfTime</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: QueryPlanningContext) -> dict:
    out: dict = {}
    if "catalog_id" in value:
        out["CatalogId"] = value["catalog_id"]
    out["DatabaseName"] = value["database_name"]
    if "query_as_of_time" in value:
        import capo_lakeformation.types.timestamp

        out["QueryAsOfTime"] = capo_lakeformation.types.timestamp._serialize_json(
            value["query_as_of_time"]
        )
    if "query_parameters" in value:
        import capo_lakeformation.types.query_parameter_map

        out["QueryParameters"] = (
            capo_lakeformation.types.query_parameter_map._serialize_json(
                value["query_parameters"]
            )
        )
    if "transaction_id" in value:
        out["TransactionId"] = value["transaction_id"]
    return out
