"""Generated from Smithy shape ``com.amazonaws.bcmdataexports#GetTableResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_data_exports.types.column_list
    import capo_bcm_data_exports.types.generic_string
    import capo_bcm_data_exports.types.table_name
    import capo_bcm_data_exports.types.table_properties


class GetTableResponse(TypedDict, closed=True):
    table_name: NotRequired["capo_bcm_data_exports.types.table_name.TableName"]
    """<p>The name of the table.</p>"""
    description: NotRequired["capo_bcm_data_exports.types.generic_string.GenericString"]
    """<p>The table description.</p>"""
    table_properties: NotRequired[
        "capo_bcm_data_exports.types.table_properties.TableProperties"
    ]
    """<p>TableProperties are additional configurations you can provide to change the data and schema of a table. Each table can have different TableProperties. Tables are not required to have any TableProperties. Each table property has a default value that it assumes if not specified.</p>"""
    schema: NotRequired["capo_bcm_data_exports.types.column_list.ColumnList"]
    """<p>The schema of the table.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetTableResponse:
    out: GetTableResponse = {}  # type: ignore[typeddict-item]
    if data.get("TableName") is not None:
        out["table_name"] = data["TableName"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("TableProperties") is not None:
        import capo_bcm_data_exports.types.table_properties

        out["table_properties"] = (
            capo_bcm_data_exports.types.table_properties._deserialize_aws_json_1_1(
                data["TableProperties"]
            )
        )
    if data.get("Schema") is not None:
        import capo_bcm_data_exports.types.column_list

        out["schema"] = (
            capo_bcm_data_exports.types.column_list._deserialize_aws_json_1_1(
                data["Schema"]
            )
        )
    return out
