"""Generated from Smithy shape ``com.amazonaws.glue#PartitionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.parameters_map
    import capo_glue.types.storage_descriptor
    import capo_glue.types.timestamp
    import capo_glue.types.value_string_list


class PartitionInput(TypedDict, closed=True):
    values: NotRequired["capo_glue.types.value_string_list.ValueStringList"]
    """<p>The values of the partition. Although this parameter is not required by the SDK, you must specify this parameter for a valid input.</p> <p>The values for the keys for the new partition must be passed as an array of String objects that must be ordered in the same order as the partition keys appearing in the Amazon S3 prefix. Otherwise Glue will add the values to the wrong keys.</p>"""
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


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PartitionInput) -> dict:
    out: dict = {}
    if "values" in value:
        import capo_glue.types.value_string_list

        out["Values"] = capo_glue.types.value_string_list._serialize_aws_json_1_1(
            value["values"]
        )
    if "last_access_time" in value:
        import capo_glue.types.timestamp

        out["LastAccessTime"] = capo_glue.types.timestamp._serialize_aws_json_1_1(
            value["last_access_time"]
        )
    if "storage_descriptor" in value:
        import capo_glue.types.storage_descriptor

        out["StorageDescriptor"] = (
            capo_glue.types.storage_descriptor._serialize_aws_json_1_1(
                value["storage_descriptor"]
            )
        )
    if "parameters" in value:
        import capo_glue.types.parameters_map

        out["Parameters"] = capo_glue.types.parameters_map._serialize_aws_json_1_1(
            value["parameters"]
        )
    if "last_analyzed_time" in value:
        import capo_glue.types.timestamp

        out["LastAnalyzedTime"] = capo_glue.types.timestamp._serialize_aws_json_1_1(
            value["last_analyzed_time"]
        )
    return out
