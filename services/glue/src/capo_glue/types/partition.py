"""Generated from Smithy shape ``com.amazonaws.glue#Partition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.catalog_id_string
    import capo_glue.types.name_string
    import capo_glue.types.parameters_map
    import capo_glue.types.storage_descriptor
    import capo_glue.types.timestamp
    import capo_glue.types.value_string_list


class Partition(TypedDict, closed=True):
    values: NotRequired["capo_glue.types.value_string_list.ValueStringList"]
    """<p>The values of the partition.</p>"""
    database_name: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The name of the catalog database in which to create the partition.</p>"""
    table_name: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The name of the database table in which to create the partition.</p>"""
    creation_time: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>The time at which the partition was created.</p>"""
    last_access_time: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>The last time at which the partition was accessed.</p>"""
    storage_descriptor: NotRequired[
        "capo_glue.types.storage_descriptor.StorageDescriptor"
    ]
    """<p>Provides information about the physical location where the partition is stored.</p>"""
    parameters: NotRequired["capo_glue.types.parameters_map.ParametersMap"]
    """<p>These key-value pairs define partition parameters.</p>"""
    last_analyzed_time: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>The last time at which column statistics were computed for this partition.</p>"""
    catalog_id: NotRequired["capo_glue.types.catalog_id_string.CatalogIdString"]
    """<p>The ID of the Data Catalog in which the partition resides.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Partition:
    out: Partition = {}  # type: ignore[typeddict-item]
    if data.get("Values") is not None:
        import capo_glue.types.value_string_list

        out["values"] = capo_glue.types.value_string_list._deserialize_aws_json_1_1(
            data["Values"]
        )
    if data.get("DatabaseName") is not None:
        out["database_name"] = data["DatabaseName"]
    if data.get("TableName") is not None:
        out["table_name"] = data["TableName"]
    if data.get("CreationTime") is not None:
        import capo_glue.types.timestamp

        out["creation_time"] = capo_glue.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("LastAccessTime") is not None:
        import capo_glue.types.timestamp

        out["last_access_time"] = capo_glue.types.timestamp._deserialize_aws_json_1_1(
            data["LastAccessTime"]
        )
    if data.get("StorageDescriptor") is not None:
        import capo_glue.types.storage_descriptor

        out["storage_descriptor"] = (
            capo_glue.types.storage_descriptor._deserialize_aws_json_1_1(
                data["StorageDescriptor"]
            )
        )
    if data.get("Parameters") is not None:
        import capo_glue.types.parameters_map

        out["parameters"] = capo_glue.types.parameters_map._deserialize_aws_json_1_1(
            data["Parameters"]
        )
    if data.get("LastAnalyzedTime") is not None:
        import capo_glue.types.timestamp

        out["last_analyzed_time"] = capo_glue.types.timestamp._deserialize_aws_json_1_1(
            data["LastAnalyzedTime"]
        )
    if data.get("CatalogId") is not None:
        out["catalog_id"] = data["CatalogId"]
    return out
