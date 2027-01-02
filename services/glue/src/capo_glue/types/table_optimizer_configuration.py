"""Generated from Smithy shape ``com.amazonaws.glue#TableOptimizerConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.arn_string
    import capo_glue.types.compaction_configuration
    import capo_glue.types.nullable_boolean
    import capo_glue.types.orphan_file_deletion_configuration
    import capo_glue.types.retention_configuration
    import capo_glue.types.table_optimizer_vpc_configuration


class TableOptimizerConfiguration(TypedDict, closed=True):
    role_arn: NotRequired["capo_glue.types.arn_string.ArnString"]
    """<p>A role passed by the caller which gives the service permission to update the resources associated with the optimizer on the caller's behalf.</p>"""
    enabled: NotRequired["capo_glue.types.nullable_boolean.NullableBoolean"]
    """<p>Whether table optimization is enabled.</p>"""
    vpc_configuration: NotRequired[
        "capo_glue.types.table_optimizer_vpc_configuration.TableOptimizerVpcConfiguration"
    ]
    """<p>A <code>TableOptimizerVpcConfiguration</code> object representing the VPC configuration for a table optimizer.</p> <p>This configuration is necessary to perform optimization on tables that are in a customer VPC.</p>"""
    compaction_configuration: NotRequired[
        "capo_glue.types.compaction_configuration.CompactionConfiguration"
    ]
    """<p>The configuration for a compaction optimizer. This configuration defines how data files in your table will be compacted to improve query performance and reduce storage costs.</p>"""
    retention_configuration: NotRequired[
        "capo_glue.types.retention_configuration.RetentionConfiguration"
    ]
    """<p>The configuration for a snapshot retention optimizer.</p>"""
    orphan_file_deletion_configuration: NotRequired[
        "capo_glue.types.orphan_file_deletion_configuration.OrphanFileDeletionConfiguration"
    ]
    """<p>The configuration for an orphan file deletion optimizer.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TableOptimizerConfiguration) -> dict:
    out: dict = {}
    if "role_arn" in value:
        out["roleArn"] = value["role_arn"]
    if "enabled" in value:
        out["enabled"] = value["enabled"]
    if "vpc_configuration" in value:
        import capo_glue.types.table_optimizer_vpc_configuration

        out["vpcConfiguration"] = (
            capo_glue.types.table_optimizer_vpc_configuration._serialize_aws_json_1_1(
                value["vpc_configuration"]
            )
        )
    if "compaction_configuration" in value:
        import capo_glue.types.compaction_configuration

        out["compactionConfiguration"] = (
            capo_glue.types.compaction_configuration._serialize_aws_json_1_1(
                value["compaction_configuration"]
            )
        )
    if "retention_configuration" in value:
        import capo_glue.types.retention_configuration

        out["retentionConfiguration"] = (
            capo_glue.types.retention_configuration._serialize_aws_json_1_1(
                value["retention_configuration"]
            )
        )
    if "orphan_file_deletion_configuration" in value:
        import capo_glue.types.orphan_file_deletion_configuration

        out["orphanFileDeletionConfiguration"] = (
            capo_glue.types.orphan_file_deletion_configuration._serialize_aws_json_1_1(
                value["orphan_file_deletion_configuration"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> TableOptimizerConfiguration:
    out: TableOptimizerConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    if data.get("enabled") is not None:
        out["enabled"] = data["enabled"]
    if data.get("vpcConfiguration") is not None:
        import capo_glue.types.table_optimizer_vpc_configuration

        out["vpc_configuration"] = (
            capo_glue.types.table_optimizer_vpc_configuration._deserialize_aws_json_1_1(
                data["vpcConfiguration"]
            )
        )
    if data.get("compactionConfiguration") is not None:
        import capo_glue.types.compaction_configuration

        out["compaction_configuration"] = (
            capo_glue.types.compaction_configuration._deserialize_aws_json_1_1(
                data["compactionConfiguration"]
            )
        )
    if data.get("retentionConfiguration") is not None:
        import capo_glue.types.retention_configuration

        out["retention_configuration"] = (
            capo_glue.types.retention_configuration._deserialize_aws_json_1_1(
                data["retentionConfiguration"]
            )
        )
    if data.get("orphanFileDeletionConfiguration") is not None:
        import capo_glue.types.orphan_file_deletion_configuration

        out["orphan_file_deletion_configuration"] = (
            capo_glue.types.orphan_file_deletion_configuration._deserialize_aws_json_1_1(
                data["orphanFileDeletionConfiguration"]
            )
        )
    return out
