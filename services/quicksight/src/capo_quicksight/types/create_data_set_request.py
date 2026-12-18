"""Generated from Smithy shape ``com.amazonaws.quicksight#CreateDataSetRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.column_group_list
    import capo_quicksight.types.column_level_permission_rule_list
    import capo_quicksight.types.data_prep_configuration
    import capo_quicksight.types.data_set_import_mode
    import capo_quicksight.types.data_set_usage_configuration
    import capo_quicksight.types.data_set_use_as
    import capo_quicksight.types.dataset_parameter_list
    import capo_quicksight.types.field_folder_map
    import capo_quicksight.types.folder_arn_list
    import capo_quicksight.types.logical_table_map
    import capo_quicksight.types.performance_configuration
    import capo_quicksight.types.physical_table_map
    import capo_quicksight.types.resource_id
    import capo_quicksight.types.resource_name
    import capo_quicksight.types.resource_permission_list
    import capo_quicksight.types.row_level_permission_data_set
    import capo_quicksight.types.row_level_permission_tag_configuration
    import capo_quicksight.types.semantic_model_configuration
    import capo_quicksight.types.tag_list
    import capo_quicksight.types.unmaterialized_calculated_column_list


class CreateDataSetRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The Amazon Web Services account ID.</p>"""
    data_set_id: "capo_quicksight.types.resource_id.ResourceId"
    """<p>An ID for the dataset that you want to create. This ID is unique per Amazon Web Services Region for each Amazon Web Services account.</p>"""
    name: "capo_quicksight.types.resource_name.ResourceName"
    """<p>The display name for the dataset.</p>"""
    physical_table_map: "capo_quicksight.types.physical_table_map.PhysicalTableMap"
    """<p>Declares the physical tables that are available in the underlying data sources.</p>"""
    logical_table_map: NotRequired[
        "capo_quicksight.types.logical_table_map.LogicalTableMap"
    ]
    """<p>Configures the combination and transformation of the data from the physical tables. This parameter is used with the legacy data preparation experience.</p>"""
    import_mode: "capo_quicksight.types.data_set_import_mode.DataSetImportMode"
    """<p>Indicates whether you want to import the data into SPICE.</p>"""
    column_groups: NotRequired[
        "capo_quicksight.types.column_group_list.ColumnGroupList"
    ]
    """<p>Groupings of columns that work together in certain Amazon Quick Sight features. Currently, only geospatial hierarchy is supported.</p>"""
    field_folders: NotRequired["capo_quicksight.types.field_folder_map.FieldFolderMap"]
    """<p>The folder that contains fields and nested subfolders for your dataset.</p>"""
    permissions: NotRequired[
        "capo_quicksight.types.resource_permission_list.ResourcePermissionList"
    ]
    """<p>A list of resource permissions on the dataset.</p>"""
    row_level_permission_data_set: NotRequired[
        "capo_quicksight.types.row_level_permission_data_set.RowLevelPermissionDataSet"
    ]
    """<p>The row-level security configuration for the data that you want to create. This parameter is used with the legacy data preparation experience.</p>"""
    row_level_permission_tag_configuration: NotRequired[
        "capo_quicksight.types.row_level_permission_tag_configuration.RowLevelPermissionTagConfiguration"
    ]
    """<p>The configuration of tags on a dataset to set row-level security. Row-level security tags are currently supported for anonymous embedding only. This parameter is used with the legacy data preparation experience.</p>"""
    column_level_permission_rules: NotRequired[
        "capo_quicksight.types.column_level_permission_rule_list.ColumnLevelPermissionRuleList"
    ]
    """<p>A set of one or more definitions of a <code> <a href="https://docs.aws.amazon.com/quicksight/latest/APIReference/API_ColumnLevelPermissionRule.html">ColumnLevelPermissionRule</a> </code>.</p>"""
    tags: NotRequired["capo_quicksight.types.tag_list.TagList"]
    """<p>Contains a map of the key-value pairs for the resource tag or tags assigned to the dataset.</p>"""
    data_set_usage_configuration: NotRequired[
        "capo_quicksight.types.data_set_usage_configuration.DataSetUsageConfiguration"
    ]
    dataset_parameters: NotRequired[
        "capo_quicksight.types.dataset_parameter_list.DatasetParameterList"
    ]
    """<p>The parameter declarations of the dataset.</p>"""
    folder_arns: NotRequired["capo_quicksight.types.folder_arn_list.FolderArnList"]
    """<p>When you create the dataset, Amazon Quick Sight adds the dataset to these folders.</p>"""
    performance_configuration: NotRequired[
        "capo_quicksight.types.performance_configuration.PerformanceConfiguration"
    ]
    """<p>The configuration for the performance optimization of the dataset that contains a <code>UniqueKey</code> configuration.</p>"""
    use_as: NotRequired["capo_quicksight.types.data_set_use_as.DataSetUseAs"]
    """<p>The usage of the dataset. <code>RLS_RULES</code> must be specified for RLS permission datasets.</p>"""
    data_prep_configuration: NotRequired[
        "capo_quicksight.types.data_prep_configuration.DataPrepConfiguration"
    ]
    """<p>The data preparation configuration for the dataset. This configuration defines the source tables, transformation steps, and destination tables used to prepare the data. Required when using the new data preparation experience.</p>"""
    semantic_model_configuration: NotRequired[
        "capo_quicksight.types.semantic_model_configuration.SemanticModelConfiguration"
    ]
    """<p>The semantic model configuration for the dataset. This configuration defines how the prepared data is structured for an analysis, including table mappings and row-level security configurations. Required when using the new data preparation experience.</p>"""
    unmaterialized_calculated_columns: NotRequired[
        "capo_quicksight.types.unmaterialized_calculated_column_list.UnmaterializedCalculatedColumnList"
    ]
    """<p>A list of unmaterialized calculated columns for the dataset. These columns are computed at analysis time and are not stored in the prepared data. You can only use this with the new data preparation experience.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateDataSetRequest) -> dict:
    out: dict = {}
    out["DataSetId"] = value["data_set_id"]
    out["Name"] = value["name"]
    import capo_quicksight.types.physical_table_map

    out["PhysicalTableMap"] = capo_quicksight.types.physical_table_map.serialize_json(
        value["physical_table_map"]
    )
    if "logical_table_map" in value:
        import capo_quicksight.types.logical_table_map

        out["LogicalTableMap"] = capo_quicksight.types.logical_table_map.serialize_json(
            value["logical_table_map"]
        )
    import capo_quicksight.types.data_set_import_mode

    out["ImportMode"] = capo_quicksight.types.data_set_import_mode.serialize_json(
        value["import_mode"]
    )
    if "column_groups" in value:
        import capo_quicksight.types.column_group_list

        out["ColumnGroups"] = capo_quicksight.types.column_group_list.serialize_json(
            value["column_groups"]
        )
    if "field_folders" in value:
        import capo_quicksight.types.field_folder_map

        out["FieldFolders"] = capo_quicksight.types.field_folder_map.serialize_json(
            value["field_folders"]
        )
    if "permissions" in value:
        import capo_quicksight.types.resource_permission_list

        out["Permissions"] = (
            capo_quicksight.types.resource_permission_list.serialize_json(
                value["permissions"]
            )
        )
    if "row_level_permission_data_set" in value:
        import capo_quicksight.types.row_level_permission_data_set

        out["RowLevelPermissionDataSet"] = (
            capo_quicksight.types.row_level_permission_data_set.serialize_json(
                value["row_level_permission_data_set"]
            )
        )
    if "row_level_permission_tag_configuration" in value:
        import capo_quicksight.types.row_level_permission_tag_configuration

        out["RowLevelPermissionTagConfiguration"] = (
            capo_quicksight.types.row_level_permission_tag_configuration.serialize_json(
                value["row_level_permission_tag_configuration"]
            )
        )
    if "column_level_permission_rules" in value:
        import capo_quicksight.types.column_level_permission_rule_list

        out["ColumnLevelPermissionRules"] = (
            capo_quicksight.types.column_level_permission_rule_list.serialize_json(
                value["column_level_permission_rules"]
            )
        )
    if "tags" in value:
        import capo_quicksight.types.tag_list

        out["Tags"] = capo_quicksight.types.tag_list.serialize_json(value["tags"])
    if "data_set_usage_configuration" in value:
        import capo_quicksight.types.data_set_usage_configuration

        out["DataSetUsageConfiguration"] = (
            capo_quicksight.types.data_set_usage_configuration.serialize_json(
                value["data_set_usage_configuration"]
            )
        )
    if "dataset_parameters" in value:
        import capo_quicksight.types.dataset_parameter_list

        out["DatasetParameters"] = (
            capo_quicksight.types.dataset_parameter_list.serialize_json(
                value["dataset_parameters"]
            )
        )
    if "folder_arns" in value:
        import capo_quicksight.types.folder_arn_list

        out["FolderArns"] = capo_quicksight.types.folder_arn_list.serialize_json(
            value["folder_arns"]
        )
    if "performance_configuration" in value:
        import capo_quicksight.types.performance_configuration

        out["PerformanceConfiguration"] = (
            capo_quicksight.types.performance_configuration.serialize_json(
                value["performance_configuration"]
            )
        )
    if "use_as" in value:
        import capo_quicksight.types.data_set_use_as

        out["UseAs"] = capo_quicksight.types.data_set_use_as.serialize_json(
            value["use_as"]
        )
    if "data_prep_configuration" in value:
        import capo_quicksight.types.data_prep_configuration

        out["DataPrepConfiguration"] = (
            capo_quicksight.types.data_prep_configuration.serialize_json(
                value["data_prep_configuration"]
            )
        )
    if "semantic_model_configuration" in value:
        import capo_quicksight.types.semantic_model_configuration

        out["SemanticModelConfiguration"] = (
            capo_quicksight.types.semantic_model_configuration.serialize_json(
                value["semantic_model_configuration"]
            )
        )
    if "unmaterialized_calculated_columns" in value:
        import capo_quicksight.types.unmaterialized_calculated_column_list

        out["UnmaterializedCalculatedColumns"] = (
            capo_quicksight.types.unmaterialized_calculated_column_list.serialize_json(
                value["unmaterialized_calculated_columns"]
            )
        )
    return out


def deserialize_json(data: dict) -> CreateDataSetRequest:
    out: CreateDataSetRequest = {}  # type: ignore[typeddict-item]
    if data.get("AwsAccountId") is not None:
        out["aws_account_id"] = data["AwsAccountId"]
    else:
        out["aws_account_id"] = ""
    if data.get("DataSetId") is not None:
        out["data_set_id"] = data["DataSetId"]
    else:
        out["data_set_id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("PhysicalTableMap") is not None:
        import capo_quicksight.types.physical_table_map

        out["physical_table_map"] = (
            capo_quicksight.types.physical_table_map.deserialize_json(
                data["PhysicalTableMap"]
            )
        )
    else:
        out["physical_table_map"] = {}
    if data.get("LogicalTableMap") is not None:
        import capo_quicksight.types.logical_table_map

        out["logical_table_map"] = (
            capo_quicksight.types.logical_table_map.deserialize_json(
                data["LogicalTableMap"]
            )
        )
    if data.get("ImportMode") is not None:
        import capo_quicksight.types.data_set_import_mode

        out["import_mode"] = (
            capo_quicksight.types.data_set_import_mode.deserialize_json(
                data["ImportMode"]
            )
        )
    else:
        import typing

        out["import_mode"] = typing.cast(
            "capo_quicksight.types.data_set_import_mode.DataSetImportMode", ""
        )
    if data.get("ColumnGroups") is not None:
        import capo_quicksight.types.column_group_list

        out["column_groups"] = capo_quicksight.types.column_group_list.deserialize_json(
            data["ColumnGroups"]
        )
    if data.get("FieldFolders") is not None:
        import capo_quicksight.types.field_folder_map

        out["field_folders"] = capo_quicksight.types.field_folder_map.deserialize_json(
            data["FieldFolders"]
        )
    if data.get("Permissions") is not None:
        import capo_quicksight.types.resource_permission_list

        out["permissions"] = (
            capo_quicksight.types.resource_permission_list.deserialize_json(
                data["Permissions"]
            )
        )
    if data.get("RowLevelPermissionDataSet") is not None:
        import capo_quicksight.types.row_level_permission_data_set

        out["row_level_permission_data_set"] = (
            capo_quicksight.types.row_level_permission_data_set.deserialize_json(
                data["RowLevelPermissionDataSet"]
            )
        )
    if data.get("RowLevelPermissionTagConfiguration") is not None:
        import capo_quicksight.types.row_level_permission_tag_configuration

        out["row_level_permission_tag_configuration"] = (
            capo_quicksight.types.row_level_permission_tag_configuration.deserialize_json(
                data["RowLevelPermissionTagConfiguration"]
            )
        )
    if data.get("ColumnLevelPermissionRules") is not None:
        import capo_quicksight.types.column_level_permission_rule_list

        out["column_level_permission_rules"] = (
            capo_quicksight.types.column_level_permission_rule_list.deserialize_json(
                data["ColumnLevelPermissionRules"]
            )
        )
    if data.get("Tags") is not None:
        import capo_quicksight.types.tag_list

        out["tags"] = capo_quicksight.types.tag_list.deserialize_json(data["Tags"])
    if data.get("DataSetUsageConfiguration") is not None:
        import capo_quicksight.types.data_set_usage_configuration

        out["data_set_usage_configuration"] = (
            capo_quicksight.types.data_set_usage_configuration.deserialize_json(
                data["DataSetUsageConfiguration"]
            )
        )
    if data.get("DatasetParameters") is not None:
        import capo_quicksight.types.dataset_parameter_list

        out["dataset_parameters"] = (
            capo_quicksight.types.dataset_parameter_list.deserialize_json(
                data["DatasetParameters"]
            )
        )
    if data.get("FolderArns") is not None:
        import capo_quicksight.types.folder_arn_list

        out["folder_arns"] = capo_quicksight.types.folder_arn_list.deserialize_json(
            data["FolderArns"]
        )
    if data.get("PerformanceConfiguration") is not None:
        import capo_quicksight.types.performance_configuration

        out["performance_configuration"] = (
            capo_quicksight.types.performance_configuration.deserialize_json(
                data["PerformanceConfiguration"]
            )
        )
    if data.get("UseAs") is not None:
        import capo_quicksight.types.data_set_use_as

        out["use_as"] = capo_quicksight.types.data_set_use_as.deserialize_json(
            data["UseAs"]
        )
    if data.get("DataPrepConfiguration") is not None:
        import capo_quicksight.types.data_prep_configuration

        out["data_prep_configuration"] = (
            capo_quicksight.types.data_prep_configuration.deserialize_json(
                data["DataPrepConfiguration"]
            )
        )
    if data.get("SemanticModelConfiguration") is not None:
        import capo_quicksight.types.semantic_model_configuration

        out["semantic_model_configuration"] = (
            capo_quicksight.types.semantic_model_configuration.deserialize_json(
                data["SemanticModelConfiguration"]
            )
        )
    if data.get("UnmaterializedCalculatedColumns") is not None:
        import capo_quicksight.types.unmaterialized_calculated_column_list

        out["unmaterialized_calculated_columns"] = (
            capo_quicksight.types.unmaterialized_calculated_column_list.deserialize_json(
                data["UnmaterializedCalculatedColumns"]
            )
        )
    return out


def redact_sensitive(value: CreateDataSetRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "physical_table_map" in value:
        import capo_quicksight.types.physical_table_map

        out["physical_table_map"] = (
            capo_quicksight.types.physical_table_map.redact_sensitive(
                value["physical_table_map"]
            )
        )
    if "logical_table_map" in value:
        import capo_quicksight.types.logical_table_map

        out["logical_table_map"] = (
            capo_quicksight.types.logical_table_map.redact_sensitive(
                value["logical_table_map"]
            )
        )
    if "row_level_permission_tag_configuration" in value:
        import capo_quicksight.types.row_level_permission_tag_configuration

        out["row_level_permission_tag_configuration"] = (
            capo_quicksight.types.row_level_permission_tag_configuration.redact_sensitive(
                value["row_level_permission_tag_configuration"]
            )
        )
    if "data_prep_configuration" in value:
        import capo_quicksight.types.data_prep_configuration

        out["data_prep_configuration"] = (
            capo_quicksight.types.data_prep_configuration.redact_sensitive(
                value["data_prep_configuration"]
            )
        )
    if "semantic_model_configuration" in value:
        import capo_quicksight.types.semantic_model_configuration

        out["semantic_model_configuration"] = (
            capo_quicksight.types.semantic_model_configuration.redact_sensitive(
                value["semantic_model_configuration"]
            )
        )
    if "unmaterialized_calculated_columns" in value:
        import capo_quicksight.types.unmaterialized_calculated_column_list

        out["unmaterialized_calculated_columns"] = (
            capo_quicksight.types.unmaterialized_calculated_column_list.redact_sensitive(
                value["unmaterialized_calculated_columns"]
            )
        )
    return out
