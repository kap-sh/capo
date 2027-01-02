"""Generated from Smithy shape ``com.amazonaws.datazone#UpdateDataSourceInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.data_source_configuration_input
    import capo_datazone.types.data_source_id
    import capo_datazone.types.description
    import capo_datazone.types.domain_id
    import capo_datazone.types.enable_setting
    import capo_datazone.types.form_input_list
    import capo_datazone.types.name
    import capo_datazone.types.recommendation_configuration
    import capo_datazone.types.schedule_configuration


class UpdateDataSourceInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The identifier of the domain in which to update a data source.</p>"""
    identifier: "capo_datazone.types.data_source_id.DataSourceId"
    """<p>The identifier of the data source to be updated.</p>"""
    name: NotRequired["capo_datazone.types.name.Name"]
    """<p>The name to be updated as part of the <code>UpdateDataSource</code> action.</p>"""
    description: NotRequired["capo_datazone.types.description.Description"]
    """<p>The description to be updated as part of the <code>UpdateDataSource</code> action.</p>"""
    enable_setting: NotRequired["capo_datazone.types.enable_setting.EnableSetting"]
    """<p>The enable setting to be updated as part of the <code>UpdateDataSource</code> action.</p>"""
    publish_on_import: NotRequired["bool"]
    """<p>The publish on import setting to be updated as part of the <code>UpdateDataSource</code> action.</p>"""
    asset_forms_input: NotRequired["capo_datazone.types.form_input_list.FormInputList"]
    """<p>The asset forms to be updated as part of the <code>UpdateDataSource</code> action.</p>"""
    schedule: NotRequired[
        "capo_datazone.types.schedule_configuration.ScheduleConfiguration"
    ]
    """<p>The schedule to be updated as part of the <code>UpdateDataSource</code> action.</p>"""
    configuration: NotRequired[
        "capo_datazone.types.data_source_configuration_input.DataSourceConfigurationInput"
    ]
    """<p>The configuration to be updated as part of the <code>UpdateDataSource</code> action.</p>"""
    recommendation: NotRequired[
        "capo_datazone.types.recommendation_configuration.RecommendationConfiguration"
    ]
    """<p>The recommendation to be updated as part of the <code>UpdateDataSource</code> action.</p>"""
    retain_permissions_on_revoke_failure: NotRequired["bool"]
    """<p>Specifies that the granted permissions are retained in case of a self-subscribe functionality failure for a data source.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateDataSourceInput) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "enable_setting" in value:
        import capo_datazone.types.enable_setting

        out["enableSetting"] = capo_datazone.types.enable_setting._serialize_json(
            value["enable_setting"]
        )
    if "publish_on_import" in value:
        out["publishOnImport"] = value["publish_on_import"]
    if "asset_forms_input" in value:
        import capo_datazone.types.form_input_list

        out["assetFormsInput"] = capo_datazone.types.form_input_list._serialize_json(
            value["asset_forms_input"]
        )
    if "schedule" in value:
        import capo_datazone.types.schedule_configuration

        out["schedule"] = capo_datazone.types.schedule_configuration._serialize_json(
            value["schedule"]
        )
    if "configuration" in value:
        import capo_datazone.types.data_source_configuration_input

        out["configuration"] = (
            capo_datazone.types.data_source_configuration_input._serialize_json(
                value["configuration"]
            )
        )
    if "recommendation" in value:
        import capo_datazone.types.recommendation_configuration

        out["recommendation"] = (
            capo_datazone.types.recommendation_configuration._serialize_json(
                value["recommendation"]
            )
        )
    if "retain_permissions_on_revoke_failure" in value:
        out["retainPermissionsOnRevokeFailure"] = value[
            "retain_permissions_on_revoke_failure"
        ]
    return out


def _redact_sensitive(value: UpdateDataSourceInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    if "asset_forms_input" in value:
        out["asset_forms_input"] = "*** Sensitive Data Redacted ***"
    if "schedule" in value:
        out["schedule"] = "*** Sensitive Data Redacted ***"
    return out
