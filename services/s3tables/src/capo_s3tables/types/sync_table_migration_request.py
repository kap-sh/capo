"""Generated from Smithy shape ``com.amazonaws.s3tables#SyncTableMigrationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.migration_output_configuration
    import capo_s3tables.types.role_arn
    import capo_s3tables.types.table_arn


class SyncTableMigrationRequest(TypedDict, closed=True):
    role_arn: "capo_s3tables.types.role_arn.RoleArn"
    """<p>The Amazon Resource Name (ARN) of the IAM role that the sync uses to read the source table and its data and to write the destination table and the reports. The role must be in your account, and its trust policy must allow <code>migration.s3tables.amazonaws.com</code> to assume it. You can limit the trust policy to the destination table bucket with the <code>aws:SourceArn</code> and <code>aws:SourceAccount</code> condition keys.</p>"""
    table_arn: "capo_s3tables.types.table_arn.TableARN"
    """<p>The Amazon Resource Name (ARN) of the destination table to sync. The table must have a migration, and you must not have called <code>CompleteTableMigration</code> for it.</p>"""
    review_migration_plan: NotRequired["bool"]
    """<p>Specifies whether the sync waits in the <code>pendingReview</code> state, so that you can review the compatibility reports before it migrates any data. Valid values:</p> <ul> <li> <p> <code>true</code> - The sync waits in <code>pendingReview</code> until you call <code>UpdateTableMigration</code> with <code>requestedState</code> set to <code>queued</code>. If you don't continue or cancel the sync within 30 days, the sync fails with <code>internalError</code>.</p> </li> <li> <p> <code>false</code> - The sync continues without waiting for review. This is the default.</p> </li> </ul>"""
    migration_output: "capo_s3tables.types.migration_output_configuration.MigrationOutputConfiguration"
    """<p>The bucket and prefixes that the sync writes its reports to. The bucket must be a general purpose bucket in your account and in the same Region as the table bucket, and the migration role must be able to write objects to it. Otherwise, the migration fails when it writes its first report.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SyncTableMigrationRequest) -> dict:
    out: dict = {}
    out["roleARN"] = value["role_arn"]
    out["tableARN"] = value["table_arn"]
    if "review_migration_plan" in value:
        out["reviewMigrationPlan"] = value["review_migration_plan"]
    import capo_s3tables.types.migration_output_configuration

    out["migrationOutput"] = (
        capo_s3tables.types.migration_output_configuration._serialize_json(
            value["migration_output"]
        )
    )
    return out
