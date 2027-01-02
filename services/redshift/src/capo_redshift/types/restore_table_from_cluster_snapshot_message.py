"""Generated from Smithy shape ``com.amazonaws.redshift#RestoreTableFromClusterSnapshotMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.boolean_optional
    import capo_redshift.types.string


class RestoreTableFromClusterSnapshotMessage(TypedDict, closed=True):
    cluster_identifier: NotRequired["capo_redshift.types.string.String"]
    """<p>The identifier of the Amazon Redshift cluster to restore the table to.</p>"""
    snapshot_identifier: NotRequired["capo_redshift.types.string.String"]
    """<p>The identifier of the snapshot to restore the table from. This snapshot must have been created from the Amazon Redshift cluster specified by the <code>ClusterIdentifier</code> parameter.</p>"""
    source_database_name: NotRequired["capo_redshift.types.string.String"]
    """<p>The name of the source database that contains the table to restore from.</p>"""
    source_schema_name: NotRequired["capo_redshift.types.string.String"]
    """<p>The name of the source schema that contains the table to restore from. If you do not specify a <code>SourceSchemaName</code> value, the default is <code>public</code>.</p>"""
    source_table_name: NotRequired["capo_redshift.types.string.String"]
    """<p>The name of the source table to restore from.</p>"""
    target_database_name: NotRequired["capo_redshift.types.string.String"]
    """<p>The name of the database to restore the table to.</p>"""
    target_schema_name: NotRequired["capo_redshift.types.string.String"]
    """<p>The name of the schema to restore the table to.</p>"""
    new_table_name: NotRequired["capo_redshift.types.string.String"]
    """<p>The name of the table to create as a result of the current request.</p>"""
    enable_case_sensitive_identifier: NotRequired[
        "capo_redshift.types.boolean_optional.BooleanOptional"
    ]
    """<p>Indicates whether name identifiers for database, schema, and table are case sensitive. If <code>true</code>, the names are case sensitive. If <code>false</code> (default), the names are not case sensitive.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: RestoreTableFromClusterSnapshotMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "cluster_identifier" in value:
        pairs.append(
            (f"{key_prefix}ClusterIdentifier", str(value["cluster_identifier"]))
        )
    if "snapshot_identifier" in value:
        pairs.append(
            (f"{key_prefix}SnapshotIdentifier", str(value["snapshot_identifier"]))
        )
    if "source_database_name" in value:
        pairs.append(
            (f"{key_prefix}SourceDatabaseName", str(value["source_database_name"]))
        )
    if "source_schema_name" in value:
        pairs.append(
            (f"{key_prefix}SourceSchemaName", str(value["source_schema_name"]))
        )
    if "source_table_name" in value:
        pairs.append((f"{key_prefix}SourceTableName", str(value["source_table_name"])))
    if "target_database_name" in value:
        pairs.append(
            (f"{key_prefix}TargetDatabaseName", str(value["target_database_name"]))
        )
    if "target_schema_name" in value:
        pairs.append(
            (f"{key_prefix}TargetSchemaName", str(value["target_schema_name"]))
        )
    if "new_table_name" in value:
        pairs.append((f"{key_prefix}NewTableName", str(value["new_table_name"])))
    if "enable_case_sensitive_identifier" in value:
        pairs.append(
            (
                f"{key_prefix}EnableCaseSensitiveIdentifier",
                "true" if value["enable_case_sensitive_identifier"] else "false",
            )
        )
