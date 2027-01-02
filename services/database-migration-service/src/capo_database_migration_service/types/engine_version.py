"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#EngineVersion``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.available_upgrades_list
    import capo_database_migration_service.types.release_status_values
    import capo_database_migration_service.types.string
    import capo_database_migration_service.types.t_stamp


class EngineVersion(TypedDict, closed=True):
    version: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The version number of the replication instance.</p>"""
    lifecycle: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The lifecycle status of the replication instance version. Valid values are <code>DEPRECATED</code>, <code>DEFAULT_VERSION</code>, and <code>ACTIVE</code>.</p>"""
    release_status: NotRequired[
        "capo_database_migration_service.types.release_status_values.ReleaseStatusValues"
    ]
    """<p>The release status of the replication instance version.</p>"""
    launch_date: NotRequired["capo_database_migration_service.types.t_stamp.TStamp"]
    """<p>The date when the replication instance version became publicly available.</p>"""
    auto_upgrade_date: NotRequired[
        "capo_database_migration_service.types.t_stamp.TStamp"
    ]
    """<p>The date when the replication instance will be automatically upgraded. This setting only applies if the <code>auto-minor-version</code> setting is enabled.</p>"""
    deprecation_date: NotRequired[
        "capo_database_migration_service.types.t_stamp.TStamp"
    ]
    """<p>The date when the replication instance version will be deprecated and can no longer be requested.</p>"""
    force_upgrade_date: NotRequired[
        "capo_database_migration_service.types.t_stamp.TStamp"
    ]
    """<p>The date when the replication instance will have a version upgrade forced.</p>"""
    available_upgrades: NotRequired[
        "capo_database_migration_service.types.available_upgrades_list.AvailableUpgradesList"
    ]
    """<p>The list of valid replication instance versions that you can upgrade to.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EngineVersion:
    out: EngineVersion = {}  # type: ignore[typeddict-item]
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    if data.get("Lifecycle") is not None:
        out["lifecycle"] = data["Lifecycle"]
    if data.get("ReleaseStatus") is not None:
        import capo_database_migration_service.types.release_status_values

        out["release_status"] = (
            capo_database_migration_service.types.release_status_values._deserialize_aws_json_1_1(
                data["ReleaseStatus"]
            )
        )
    if data.get("LaunchDate") is not None:
        import capo_database_migration_service.types.t_stamp

        out["launch_date"] = (
            capo_database_migration_service.types.t_stamp._deserialize_aws_json_1_1(
                data["LaunchDate"]
            )
        )
    if data.get("AutoUpgradeDate") is not None:
        import capo_database_migration_service.types.t_stamp

        out["auto_upgrade_date"] = (
            capo_database_migration_service.types.t_stamp._deserialize_aws_json_1_1(
                data["AutoUpgradeDate"]
            )
        )
    if data.get("DeprecationDate") is not None:
        import capo_database_migration_service.types.t_stamp

        out["deprecation_date"] = (
            capo_database_migration_service.types.t_stamp._deserialize_aws_json_1_1(
                data["DeprecationDate"]
            )
        )
    if data.get("ForceUpgradeDate") is not None:
        import capo_database_migration_service.types.t_stamp

        out["force_upgrade_date"] = (
            capo_database_migration_service.types.t_stamp._deserialize_aws_json_1_1(
                data["ForceUpgradeDate"]
            )
        )
    if data.get("AvailableUpgrades") is not None:
        import capo_database_migration_service.types.available_upgrades_list

        out["available_upgrades"] = (
            capo_database_migration_service.types.available_upgrades_list._deserialize_aws_json_1_1(
                data["AvailableUpgrades"]
            )
        )
    return out
