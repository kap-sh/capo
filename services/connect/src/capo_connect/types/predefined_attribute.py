"""Generated from Smithy shape ``com.amazonaws.connect#PredefinedAttribute``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.predefined_attribute_configuration
    import capo_connect.types.predefined_attribute_name
    import capo_connect.types.predefined_attribute_purpose_name_list
    import capo_connect.types.predefined_attribute_values
    import capo_connect.types.region_name
    import capo_connect.types.timestamp


class PredefinedAttribute(TypedDict, closed=True):
    name: NotRequired[
        "capo_connect.types.predefined_attribute_name.PredefinedAttributeName"
    ]
    """<p>The name of the predefined attribute.</p>"""
    values: NotRequired[
        "capo_connect.types.predefined_attribute_values.PredefinedAttributeValues"
    ]
    """<p>The values of the predefined attribute.</p>"""
    purposes: NotRequired[
        "capo_connect.types.predefined_attribute_purpose_name_list.PredefinedAttributePurposeNameList"
    ]
    """<p>Values that enable you to categorize your predefined attributes. You can use them in custom UI elements across the Connect Customer admin website.</p>"""
    attribute_configuration: NotRequired[
        "capo_connect.types.predefined_attribute_configuration.PredefinedAttributeConfiguration"
    ]
    """<p>Custom metadata that is associated to predefined attributes to control behavior in upstream services, such as controlling how a predefined attribute should be displayed in the Connect Customer admin website.</p>"""
    last_modified_time: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>Last modified time.</p>"""
    last_modified_region: NotRequired["capo_connect.types.region_name.RegionName"]
    """<p>Last modified region.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PredefinedAttribute:
    out: PredefinedAttribute = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Values") is not None:
        import capo_connect.types.predefined_attribute_values

        out["values"] = (
            capo_connect.types.predefined_attribute_values._deserialize_json(
                data["Values"]
            )
        )
    if data.get("Purposes") is not None:
        import capo_connect.types.predefined_attribute_purpose_name_list

        out["purposes"] = (
            capo_connect.types.predefined_attribute_purpose_name_list._deserialize_json(
                data["Purposes"]
            )
        )
    if data.get("AttributeConfiguration") is not None:
        import capo_connect.types.predefined_attribute_configuration

        out["attribute_configuration"] = (
            capo_connect.types.predefined_attribute_configuration._deserialize_json(
                data["AttributeConfiguration"]
            )
        )
    if data.get("LastModifiedTime") is not None:
        import capo_connect.types.timestamp

        out["last_modified_time"] = capo_connect.types.timestamp._deserialize_json(
            data["LastModifiedTime"]
        )
    if data.get("LastModifiedRegion") is not None:
        out["last_modified_region"] = data["LastModifiedRegion"]
    return out
