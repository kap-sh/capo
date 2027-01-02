"""Generated from Smithy shape ``com.amazonaws.glue#IcebergCompactionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.compaction_strategy
    import capo_glue.types.nullable_integer


class IcebergCompactionConfiguration(TypedDict, closed=True):
    strategy: NotRequired["capo_glue.types.compaction_strategy.CompactionStrategy"]
    """<p>The strategy to use for compaction. Valid values are:</p> <ul> <li> <p> <code>binpack</code>: Combines small files into larger files, typically targeting sizes over 100MB, while applying any pending deletes. This is the recommended compaction strategy for most use cases. </p> </li> <li> <p> <code>sort</code>: Organizes data based on specified columns which are sorted hierarchically during compaction, improving query performance for filtered operations. This strategy is recommended when your queries frequently filter on specific columns. To use this strategy, you must first define a sort order in your Iceberg table properties using the <code>sort_order</code> table property.</p> </li> <li> <p> <code>z-order</code>: Optimizes data organization by blending multiple attributes into a single scalar value that can be used for sorting, allowing efficient querying across multiple dimensions. This strategy is recommended when you need to query data across multiple dimensions simultaneously. To use this strategy, you must first define a sort order in your Iceberg table properties using the <code>sort_order</code> table property. </p> </li> </ul> <p>If an input is not provided, the default value 'binpack' will be used.</p>"""
    min_input_files: NotRequired["capo_glue.types.nullable_integer.NullableInteger"]
    """<p>The minimum number of data files that must be present in a partition before compaction will actually compact files. This parameter helps control when compaction is triggered, preventing unnecessary compaction operations on partitions with few files. If an input is not provided, the default value 100 will be used.</p>"""
    delete_file_threshold: NotRequired[
        "capo_glue.types.nullable_integer.NullableInteger"
    ]
    """<p>The minimum number of deletes that must be present in a data file to make it eligible for compaction. This parameter helps optimize compaction by focusing on files that contain a significant number of delete operations, which can improve query performance by removing deleted records. If an input is not provided, the default value 1 will be used.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: IcebergCompactionConfiguration) -> dict:
    out: dict = {}
    if "strategy" in value:
        import capo_glue.types.compaction_strategy

        out["strategy"] = capo_glue.types.compaction_strategy._serialize_aws_json_1_1(
            value["strategy"]
        )
    if "min_input_files" in value:
        out["minInputFiles"] = value["min_input_files"]
    if "delete_file_threshold" in value:
        out["deleteFileThreshold"] = value["delete_file_threshold"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> IcebergCompactionConfiguration:
    out: IcebergCompactionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("strategy") is not None:
        import capo_glue.types.compaction_strategy

        out["strategy"] = capo_glue.types.compaction_strategy._deserialize_aws_json_1_1(
            data["strategy"]
        )
    if data.get("minInputFiles") is not None:
        out["min_input_files"] = data["minInputFiles"]
    if data.get("deleteFileThreshold") is not None:
        out["delete_file_threshold"] = data["deleteFileThreshold"]
    return out
