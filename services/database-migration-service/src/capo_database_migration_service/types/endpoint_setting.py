"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#EndpointSetting``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.boolean_optional
    import capo_database_migration_service.types.endpoint_setting_enum_values
    import capo_database_migration_service.types.endpoint_setting_type_value
    import capo_database_migration_service.types.integer_optional
    import capo_database_migration_service.types.string


class EndpointSetting(TypedDict, closed=True):
    name: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The name that you want to give the endpoint settings.</p>"""
    type: NotRequired[
        "capo_database_migration_service.types.endpoint_setting_type_value.EndpointSettingTypeValue"
    ]
    """<p>The type of endpoint. Valid values are <code>source</code> and <code>target</code>.</p>"""
    enum_values: NotRequired[
        "capo_database_migration_service.types.endpoint_setting_enum_values.EndpointSettingEnumValues"
    ]
    """<p>Enumerated values to use for this endpoint.</p>"""
    sensitive: NotRequired[
        "capo_database_migration_service.types.boolean_optional.BooleanOptional"
    ]
    """<p>A value that marks this endpoint setting as sensitive.</p>"""
    units: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The unit of measure for this endpoint setting.</p>"""
    applicability: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The relevance or validity of an endpoint setting for an engine name and its endpoint type.</p>"""
    int_value_min: NotRequired[
        "capo_database_migration_service.types.integer_optional.IntegerOptional"
    ]
    """<p>The minimum value of an endpoint setting that is of type <code>int</code>.</p>"""
    int_value_max: NotRequired[
        "capo_database_migration_service.types.integer_optional.IntegerOptional"
    ]
    """<p>The maximum value of an endpoint setting that is of type <code>int</code>.</p>"""
    default_value: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The default value of the endpoint setting if no value is specified using <code>CreateEndpoint</code> or <code>ModifyEndpoint</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EndpointSetting:
    out: EndpointSetting = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Type") is not None:
        import capo_database_migration_service.types.endpoint_setting_type_value

        out["type"] = (
            capo_database_migration_service.types.endpoint_setting_type_value._deserialize_aws_json_1_1(
                data["Type"]
            )
        )
    if data.get("EnumValues") is not None:
        import capo_database_migration_service.types.endpoint_setting_enum_values

        out["enum_values"] = (
            capo_database_migration_service.types.endpoint_setting_enum_values._deserialize_aws_json_1_1(
                data["EnumValues"]
            )
        )
    if data.get("Sensitive") is not None:
        out["sensitive"] = data["Sensitive"]
    if data.get("Units") is not None:
        out["units"] = data["Units"]
    if data.get("Applicability") is not None:
        out["applicability"] = data["Applicability"]
    if data.get("IntValueMin") is not None:
        out["int_value_min"] = data["IntValueMin"]
    if data.get("IntValueMax") is not None:
        out["int_value_max"] = data["IntValueMax"]
    if data.get("DefaultValue") is not None:
        out["default_value"] = data["DefaultValue"]
    return out
