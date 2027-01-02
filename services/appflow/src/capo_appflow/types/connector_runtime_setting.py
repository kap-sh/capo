"""Generated from Smithy shape ``com.amazonaws.appflow#ConnectorRuntimeSetting``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appflow.types.boolean
    import capo_appflow.types.connector_runtime_setting_data_type
    import capo_appflow.types.connector_runtime_setting_scope
    import capo_appflow.types.connector_supplied_value_option_list
    import capo_appflow.types.description
    import capo_appflow.types.key
    import capo_appflow.types.label


class ConnectorRuntimeSetting(TypedDict, closed=True):
    key: NotRequired["capo_appflow.types.key.Key"]
    """<p>Contains value information about the connector runtime setting.</p>"""
    data_type: NotRequired[
        "capo_appflow.types.connector_runtime_setting_data_type.ConnectorRuntimeSettingDataType"
    ]
    """<p>Data type of the connector runtime setting.</p>"""
    is_required: "capo_appflow.types.boolean.Boolean"
    """<p>Indicates whether this connector runtime setting is required.</p>"""
    label: NotRequired["capo_appflow.types.label.Label"]
    """<p>A label used for connector runtime setting.</p>"""
    description: NotRequired["capo_appflow.types.description.Description"]
    """<p>A description about the connector runtime setting.</p>"""
    scope: NotRequired[
        "capo_appflow.types.connector_runtime_setting_scope.ConnectorRuntimeSettingScope"
    ]
    """<p>Indicates the scope of the connector runtime setting.</p>"""
    connector_supplied_value_options: NotRequired[
        "capo_appflow.types.connector_supplied_value_option_list.ConnectorSuppliedValueOptionList"
    ]
    """<p>Contains default values for the connector runtime setting that are supplied by the connector.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConnectorRuntimeSetting:
    out: ConnectorRuntimeSetting = {}  # type: ignore[typeddict-item]
    if data.get("key") is not None:
        out["key"] = data["key"]
    if data.get("dataType") is not None:
        out["data_type"] = data["dataType"]
    if data.get("isRequired") is not None:
        out["is_required"] = data["isRequired"]
    else:
        out["is_required"] = False
    if data.get("label") is not None:
        out["label"] = data["label"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("scope") is not None:
        out["scope"] = data["scope"]
    if data.get("connectorSuppliedValueOptions") is not None:
        import capo_appflow.types.connector_supplied_value_option_list

        out["connector_supplied_value_options"] = (
            capo_appflow.types.connector_supplied_value_option_list._deserialize_json(
                data["connectorSuppliedValueOptions"]
            )
        )
    return out
