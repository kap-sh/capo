"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#ConfigurationTag``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_discovery_service.types.configuration_id
    import capo_application_discovery_service.types.configuration_item_type
    import capo_application_discovery_service.types.tag_key
    import capo_application_discovery_service.types.tag_value
    import capo_application_discovery_service.types.time_stamp


class ConfigurationTag(TypedDict, closed=True):
    configuration_type: NotRequired[
        "capo_application_discovery_service.types.configuration_item_type.ConfigurationItemType"
    ]
    """<p>A type of IT asset to tag.</p>"""
    configuration_id: NotRequired[
        "capo_application_discovery_service.types.configuration_id.ConfigurationId"
    ]
    """<p>The configuration ID for the item to tag. You can specify a list of keys and values.</p>"""
    key: NotRequired["capo_application_discovery_service.types.tag_key.TagKey"]
    """<p>A type of tag on which to filter. For example, <i>serverType</i>.</p>"""
    value: NotRequired["capo_application_discovery_service.types.tag_value.TagValue"]
    """<p>A value on which to filter. For example <i>key = serverType</i> and <i>value = web server</i>.</p>"""
    time_of_creation: NotRequired[
        "capo_application_discovery_service.types.time_stamp.TimeStamp"
    ]
    """<p>The time the configuration tag was created in Coordinated Universal Time (UTC).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ConfigurationTag:
    out: ConfigurationTag = {}  # type: ignore[typeddict-item]
    if data.get("configurationType") is not None:
        import capo_application_discovery_service.types.configuration_item_type

        out["configuration_type"] = (
            capo_application_discovery_service.types.configuration_item_type._deserialize_aws_json_1_1(
                data["configurationType"]
            )
        )
    if data.get("configurationId") is not None:
        out["configuration_id"] = data["configurationId"]
    if data.get("key") is not None:
        out["key"] = data["key"]
    if data.get("value") is not None:
        out["value"] = data["value"]
    if data.get("timeOfCreation") is not None:
        import capo_application_discovery_service.types.time_stamp

        out["time_of_creation"] = (
            capo_application_discovery_service.types.time_stamp._deserialize_aws_json_1_1(
                data["timeOfCreation"]
            )
        )
    return out
