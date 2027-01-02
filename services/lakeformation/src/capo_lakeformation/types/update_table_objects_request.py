"""Generated from Smithy shape ``com.amazonaws.lakeformation#UpdateTableObjectsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.catalog_id_string
    import capo_lakeformation.types.name_string
    import capo_lakeformation.types.transaction_id_string
    import capo_lakeformation.types.write_operation_list


class UpdateTableObjectsRequest(TypedDict, closed=True):
    catalog_id: NotRequired[
        "capo_lakeformation.types.catalog_id_string.CatalogIdString"
    ]
    """<p>The catalog containing the governed table to update. Defaults to the caller’s account ID.</p>"""
    database_name: "capo_lakeformation.types.name_string.NameString"
    """<p>The database containing the governed table to update.</p>"""
    table_name: "capo_lakeformation.types.name_string.NameString"
    """<p>The governed table to update.</p>"""
    transaction_id: NotRequired[
        "capo_lakeformation.types.transaction_id_string.TransactionIdString"
    ]
    """<p>The transaction at which to do the write.</p>"""
    write_operations: "capo_lakeformation.types.write_operation_list.WriteOperationList"
    """<p>A list of <code>WriteOperation</code> objects that define an object to add to or delete from the manifest for a governed table.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateTableObjectsRequest) -> dict:
    out: dict = {}
    if "catalog_id" in value:
        out["CatalogId"] = value["catalog_id"]
    out["DatabaseName"] = value["database_name"]
    out["TableName"] = value["table_name"]
    if "transaction_id" in value:
        out["TransactionId"] = value["transaction_id"]
    import capo_lakeformation.types.write_operation_list

    out["WriteOperations"] = (
        capo_lakeformation.types.write_operation_list._serialize_json(
            value["write_operations"]
        )
    )
    return out
