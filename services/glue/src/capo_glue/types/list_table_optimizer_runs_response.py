"""Generated from Smithy shape ``com.amazonaws.glue#ListTableOptimizerRunsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.catalog_id_string
    import capo_glue.types.list_table_optimizer_runs_token
    import capo_glue.types.name_string
    import capo_glue.types.table_optimizer_runs


class ListTableOptimizerRunsResponse(TypedDict, closed=True):
    catalog_id: NotRequired["capo_glue.types.catalog_id_string.CatalogIdString"]
    """<p>The Catalog ID of the table.</p>"""
    database_name: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The name of the database in the catalog in which the table resides.</p>"""
    table_name: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The name of the table.</p>"""
    next_token: NotRequired[
        "capo_glue.types.list_table_optimizer_runs_token.ListTableOptimizerRunsToken"
    ]
    """<p>A continuation token for paginating the returned list of optimizer runs, returned if the current segment of the list is not the last.</p>"""
    table_optimizer_runs: NotRequired[
        "capo_glue.types.table_optimizer_runs.TableOptimizerRuns"
    ]
    """<p>A list of the optimizer runs associated with a table.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTableOptimizerRunsResponse:
    out: ListTableOptimizerRunsResponse = {}  # type: ignore[typeddict-item]
    if data.get("CatalogId") is not None:
        out["catalog_id"] = data["CatalogId"]
    if data.get("DatabaseName") is not None:
        out["database_name"] = data["DatabaseName"]
    if data.get("TableName") is not None:
        out["table_name"] = data["TableName"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("TableOptimizerRuns") is not None:
        import capo_glue.types.table_optimizer_runs

        out["table_optimizer_runs"] = (
            capo_glue.types.table_optimizer_runs._deserialize_aws_json_1_1(
                data["TableOptimizerRuns"]
            )
        )
    return out
