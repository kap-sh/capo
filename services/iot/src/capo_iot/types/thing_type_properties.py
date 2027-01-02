"""Generated from Smithy shape ``com.amazonaws.iot#ThingTypeProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.mqtt5_configuration
    import capo_iot.types.searchable_attributes
    import capo_iot.types.thing_type_description


class ThingTypeProperties(TypedDict, closed=True):
    thing_type_description: NotRequired[
        "capo_iot.types.thing_type_description.ThingTypeDescription"
    ]
    """<p>The description of the thing type.</p>"""
    searchable_attributes: NotRequired[
        "capo_iot.types.searchable_attributes.SearchableAttributes"
    ]
    """<p>A list of searchable thing attribute names.</p>"""
    mqtt5_configuration: NotRequired[
        "capo_iot.types.mqtt5_configuration.Mqtt5Configuration"
    ]
    """<p>The configuration to add user-defined properties to enrich MQTT 5 messages.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ThingTypeProperties) -> dict:
    out: dict = {}
    if "thing_type_description" in value:
        out["thingTypeDescription"] = value["thing_type_description"]
    if "searchable_attributes" in value:
        import capo_iot.types.searchable_attributes

        out["searchableAttributes"] = (
            capo_iot.types.searchable_attributes._serialize_json(
                value["searchable_attributes"]
            )
        )
    if "mqtt5_configuration" in value:
        import capo_iot.types.mqtt5_configuration

        out["mqtt5Configuration"] = capo_iot.types.mqtt5_configuration._serialize_json(
            value["mqtt5_configuration"]
        )
    return out


def _deserialize_json(data: dict) -> ThingTypeProperties:
    out: ThingTypeProperties = {}  # type: ignore[typeddict-item]
    if data.get("thingTypeDescription") is not None:
        out["thing_type_description"] = data["thingTypeDescription"]
    if data.get("searchableAttributes") is not None:
        import capo_iot.types.searchable_attributes

        out["searchable_attributes"] = (
            capo_iot.types.searchable_attributes._deserialize_json(
                data["searchableAttributes"]
            )
        )
    if data.get("mqtt5Configuration") is not None:
        import capo_iot.types.mqtt5_configuration

        out["mqtt5_configuration"] = (
            capo_iot.types.mqtt5_configuration._deserialize_json(
                data["mqtt5Configuration"]
            )
        )
    return out
