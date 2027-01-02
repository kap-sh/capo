"""Generated from Smithy shape ``com.amazonaws.neptune#DBEngineVersion``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.boolean
    import capo_neptune.types.character_set
    import capo_neptune.types.log_type_list
    import capo_neptune.types.string
    import capo_neptune.types.supported_character_sets_list
    import capo_neptune.types.supported_timezones_list
    import capo_neptune.types.valid_upgrade_target_list


class DBEngineVersion(TypedDict, closed=True):
    engine: NotRequired["capo_neptune.types.string.String"]
    """<p>The name of the database engine.</p>"""
    engine_version: NotRequired["capo_neptune.types.string.String"]
    """<p>The version number of the database engine.</p>"""
    db_parameter_group_family: NotRequired["capo_neptune.types.string.String"]
    """<p>The name of the DB parameter group family for the database engine.</p>"""
    db_engine_description: NotRequired["capo_neptune.types.string.String"]
    """<p>The description of the database engine.</p>"""
    db_engine_version_description: NotRequired["capo_neptune.types.string.String"]
    """<p>The description of the database engine version.</p>"""
    default_character_set: NotRequired["capo_neptune.types.character_set.CharacterSet"]
    """<p> <i>(Not supported by Neptune)</i> </p>"""
    supported_character_sets: NotRequired[
        "capo_neptune.types.supported_character_sets_list.SupportedCharacterSetsList"
    ]
    """<p> <i>(Not supported by Neptune)</i> </p>"""
    valid_upgrade_target: NotRequired[
        "capo_neptune.types.valid_upgrade_target_list.ValidUpgradeTargetList"
    ]
    """<p>A list of engine versions that this database engine version can be upgraded to.</p>"""
    supported_timezones: NotRequired[
        "capo_neptune.types.supported_timezones_list.SupportedTimezonesList"
    ]
    """<p>A list of the time zones supported by this engine for the <code>Timezone</code> parameter of the <code>CreateDBInstance</code> action.</p>"""
    exportable_log_types: NotRequired["capo_neptune.types.log_type_list.LogTypeList"]
    """<p>The types of logs that the database engine has available for export to CloudWatch Logs.</p>"""
    supports_log_exports_to_cloudwatch_logs: NotRequired[
        "capo_neptune.types.boolean.Boolean"
    ]
    """<p>A value that indicates whether the engine version supports exporting the log types specified by ExportableLogTypes to CloudWatch Logs.</p>"""
    supports_read_replica: NotRequired["capo_neptune.types.boolean.Boolean"]
    """<p>Indicates whether the database engine version supports read replicas.</p>"""
    supports_global_databases: NotRequired["capo_neptune.types.boolean.Boolean"]
    """<p>A value that indicates whether you can use Aurora global databases with a specific DB engine version.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBEngineVersion:
    out: DBEngineVersion = {}  # type: ignore[typeddict-item]
    child_engine = el.find("Engine")
    if child_engine is not None:
        out["engine"] = str(child_engine.text or "")
    child_engine_version = el.find("EngineVersion")
    if child_engine_version is not None:
        out["engine_version"] = str(child_engine_version.text or "")
    child_db_parameter_group_family = el.find("DBParameterGroupFamily")
    if child_db_parameter_group_family is not None:
        out["db_parameter_group_family"] = str(
            child_db_parameter_group_family.text or ""
        )
    child_db_engine_description = el.find("DBEngineDescription")
    if child_db_engine_description is not None:
        out["db_engine_description"] = str(child_db_engine_description.text or "")
    child_db_engine_version_description = el.find("DBEngineVersionDescription")
    if child_db_engine_version_description is not None:
        out["db_engine_version_description"] = str(
            child_db_engine_version_description.text or ""
        )
    child_default_character_set = el.find("DefaultCharacterSet")
    if child_default_character_set is not None:
        import capo_neptune.types.character_set

        out["default_character_set"] = (
            capo_neptune.types.character_set._deserialize_query(
                child_default_character_set
            )
        )
    child_supported_character_sets = el.find("SupportedCharacterSets")
    if child_supported_character_sets is not None:
        import capo_neptune.types.supported_character_sets_list

        out["supported_character_sets"] = (
            capo_neptune.types.supported_character_sets_list._deserialize_query(
                child_supported_character_sets
            )
        )
    child_valid_upgrade_target = el.find("ValidUpgradeTarget")
    if child_valid_upgrade_target is not None:
        import capo_neptune.types.valid_upgrade_target_list

        out["valid_upgrade_target"] = (
            capo_neptune.types.valid_upgrade_target_list._deserialize_query(
                child_valid_upgrade_target
            )
        )
    child_supported_timezones = el.find("SupportedTimezones")
    if child_supported_timezones is not None:
        import capo_neptune.types.supported_timezones_list

        out["supported_timezones"] = (
            capo_neptune.types.supported_timezones_list._deserialize_query(
                child_supported_timezones
            )
        )
    child_exportable_log_types = el.find("ExportableLogTypes")
    if child_exportable_log_types is not None:
        import capo_neptune.types.log_type_list

        out["exportable_log_types"] = (
            capo_neptune.types.log_type_list._deserialize_query(
                child_exportable_log_types
            )
        )
    child_supports_log_exports_to_cloudwatch_logs = el.find(
        "SupportsLogExportsToCloudwatchLogs"
    )
    if child_supports_log_exports_to_cloudwatch_logs is not None:
        out["supports_log_exports_to_cloudwatch_logs"] = (
            child_supports_log_exports_to_cloudwatch_logs.text or ""
        ).lower() == "true"
    child_supports_read_replica = el.find("SupportsReadReplica")
    if child_supports_read_replica is not None:
        out["supports_read_replica"] = (
            child_supports_read_replica.text or ""
        ).lower() == "true"
    child_supports_global_databases = el.find("SupportsGlobalDatabases")
    if child_supports_global_databases is not None:
        out["supports_global_databases"] = (
            child_supports_global_databases.text or ""
        ).lower() == "true"
    return out
