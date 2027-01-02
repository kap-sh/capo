"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#PropertyDefinitionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.boolean
    import capo_iottwinmaker.types.configuration
    import capo_iottwinmaker.types.data_type
    import capo_iottwinmaker.types.data_value
    import capo_iottwinmaker.types.property_display_name


class PropertyDefinitionRequest(TypedDict, closed=True):
    data_type: NotRequired["capo_iottwinmaker.types.data_type.DataType"]
    """<p>An object that contains information about the data type.</p>"""
    is_required_in_entity: NotRequired["capo_iottwinmaker.types.boolean.Boolean"]
    """<p>A Boolean value that specifies whether the property is required.</p>"""
    is_external_id: NotRequired["capo_iottwinmaker.types.boolean.Boolean"]
    """<p>A Boolean value that specifies whether the property ID comes from an external data store.</p>"""
    is_stored_externally: NotRequired["capo_iottwinmaker.types.boolean.Boolean"]
    """<p>A Boolean value that specifies whether the property is stored externally.</p>"""
    is_time_series: NotRequired["capo_iottwinmaker.types.boolean.Boolean"]
    """<p>A Boolean value that specifies whether the property consists of time series data.</p>"""
    default_value: NotRequired["capo_iottwinmaker.types.data_value.DataValue"]
    """<p>An object that contains the default value.</p>"""
    configuration: NotRequired["capo_iottwinmaker.types.configuration.Configuration"]
    """<p>A mapping that specifies configuration information about the property. Use this field to specify information that you read from and write to an external source.</p>"""
    display_name: NotRequired[
        "capo_iottwinmaker.types.property_display_name.PropertyDisplayName"
    ]
    """<p>A friendly name for the property.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PropertyDefinitionRequest) -> dict:
    out: dict = {}
    if "data_type" in value:
        import capo_iottwinmaker.types.data_type

        out["dataType"] = capo_iottwinmaker.types.data_type._serialize_json(
            value["data_type"]
        )
    if "is_required_in_entity" in value:
        out["isRequiredInEntity"] = value["is_required_in_entity"]
    if "is_external_id" in value:
        out["isExternalId"] = value["is_external_id"]
    if "is_stored_externally" in value:
        out["isStoredExternally"] = value["is_stored_externally"]
    if "is_time_series" in value:
        out["isTimeSeries"] = value["is_time_series"]
    if "default_value" in value:
        import capo_iottwinmaker.types.data_value

        out["defaultValue"] = capo_iottwinmaker.types.data_value._serialize_json(
            value["default_value"]
        )
    if "configuration" in value:
        import capo_iottwinmaker.types.configuration

        out["configuration"] = capo_iottwinmaker.types.configuration._serialize_json(
            value["configuration"]
        )
    if "display_name" in value:
        out["displayName"] = value["display_name"]
    return out
