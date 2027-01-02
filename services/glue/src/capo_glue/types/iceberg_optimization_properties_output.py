"""Generated from Smithy shape ``com.amazonaws.glue#IcebergOptimizationPropertiesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.iam_role_arn
    import capo_glue.types.parameters_map
    import capo_glue.types.timestamp


class IcebergOptimizationPropertiesOutput(TypedDict, closed=True):
    role_arn: NotRequired["capo_glue.types.iam_role_arn.IAMRoleArn"]
    """<p>The Amazon Resource Name (ARN) of the IAM role that is used to perform Iceberg table optimization operations.</p>"""
    compaction: NotRequired["capo_glue.types.parameters_map.ParametersMap"]
    """<p>A map of key-value pairs that specify configuration parameters for Iceberg table compaction operations, which optimize the layout of data files to improve query performance.</p>"""
    retention: NotRequired["capo_glue.types.parameters_map.ParametersMap"]
    """<p>A map of key-value pairs that specify configuration parameters for Iceberg table retention operations, which manage the lifecycle of table snapshots to control storage costs.</p>"""
    orphan_file_deletion: NotRequired["capo_glue.types.parameters_map.ParametersMap"]
    """<p>A map of key-value pairs that specify configuration parameters for Iceberg orphan file deletion operations, which identify and remove files that are no longer referenced by the table metadata.</p>"""
    last_updated_time: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>The timestamp when the Iceberg optimization properties were last updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> IcebergOptimizationPropertiesOutput:
    out: IcebergOptimizationPropertiesOutput = {}  # type: ignore[typeddict-item]
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    if data.get("Compaction") is not None:
        import capo_glue.types.parameters_map

        out["compaction"] = capo_glue.types.parameters_map._deserialize_aws_json_1_1(
            data["Compaction"]
        )
    if data.get("Retention") is not None:
        import capo_glue.types.parameters_map

        out["retention"] = capo_glue.types.parameters_map._deserialize_aws_json_1_1(
            data["Retention"]
        )
    if data.get("OrphanFileDeletion") is not None:
        import capo_glue.types.parameters_map

        out["orphan_file_deletion"] = (
            capo_glue.types.parameters_map._deserialize_aws_json_1_1(
                data["OrphanFileDeletion"]
            )
        )
    if data.get("LastUpdatedTime") is not None:
        import capo_glue.types.timestamp

        out["last_updated_time"] = capo_glue.types.timestamp._deserialize_aws_json_1_1(
            data["LastUpdatedTime"]
        )
    return out
