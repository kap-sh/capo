"""Generated from Smithy shape ``com.amazonaws.s3tables#StartTableMigrationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.data_migration_settings
    import capo_s3tables.types.destination_table
    import capo_s3tables.types.migration_output_configuration
    import capo_s3tables.types.migration_source_type
    import capo_s3tables.types.role_arn
    import capo_s3tables.types.source_configuration


class StartTableMigrationRequest(TypedDict, closed=True):
    role_arn: "capo_s3tables.types.role_arn.RoleArn"
    """<p>The Amazon Resource Name (ARN) of the IAM role that the migration uses to read the source table and its data and to write the destination table and the reports. The role must be in your account, and its trust policy must allow <code>migration.s3tables.amazonaws.com</code> to assume it. You can limit the trust policy to the destination table bucket with the <code>aws:SourceArn</code> and <code>aws:SourceAccount</code> condition keys.</p>"""
    destination_table: "capo_s3tables.types.destination_table.DestinationTable"
    """<p>The table to create and migrate the source into.</p>"""
    source_type: "capo_s3tables.types.migration_source_type.MigrationSourceType"
    """<p>The type of the source. It must match the member that you set in <code>source</code>.</p>"""
    source: "capo_s3tables.types.source_configuration.SourceConfiguration"
    """<p>The source table to migrate.</p>"""
    data_migration: NotRequired[
        "capo_s3tables.types.data_migration_settings.DataMigrationSettings"
    ]
    """<p>The maintenance settings and migration policies for the destination table.</p>"""
    review_migration_plan: NotRequired["bool"]
    """<p>Specifies whether the migration waits in the <code>pendingReview</code> state, so that you can review the compatibility reports before it migrates any data. Valid values:</p> <ul> <li> <p> <code>true</code> - The migration waits in <code>pendingReview</code> until you call <code>UpdateTableMigration</code> with <code>requestedState</code> set to <code>queued</code>. If you don't continue or cancel the migration within 30 days, the migration fails with <code>internalError</code>.</p> </li> <li> <p> <code>false</code> - The migration continues without waiting for review. This is the default.</p> </li> </ul>"""
    migration_output: "capo_s3tables.types.migration_output_configuration.MigrationOutputConfiguration"
    """<p>The bucket and prefixes that the migration writes its reports to. The bucket must be a general purpose bucket in your account and in the same Region as the table bucket, and the migration role must be able to write objects to it. Otherwise, the migration fails when it writes its first report.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartTableMigrationRequest) -> dict:
    out: dict = {}
    out["roleARN"] = value["role_arn"]
    import capo_s3tables.types.destination_table

    out["destinationTable"] = capo_s3tables.types.destination_table._serialize_json(
        value["destination_table"]
    )
    import capo_s3tables.types.migration_source_type

    out["sourceType"] = capo_s3tables.types.migration_source_type._serialize_json(
        value["source_type"]
    )
    import capo_s3tables.types.source_configuration

    out["source"] = capo_s3tables.types.source_configuration._serialize_json(
        value["source"]
    )
    if "data_migration" in value:
        import capo_s3tables.types.data_migration_settings

        out["dataMigration"] = (
            capo_s3tables.types.data_migration_settings._serialize_json(
                value["data_migration"]
            )
        )
    if "review_migration_plan" in value:
        out["reviewMigrationPlan"] = value["review_migration_plan"]
    import capo_s3tables.types.migration_output_configuration

    out["migrationOutput"] = (
        capo_s3tables.types.migration_output_configuration._serialize_json(
            value["migration_output"]
        )
    )
    return out
