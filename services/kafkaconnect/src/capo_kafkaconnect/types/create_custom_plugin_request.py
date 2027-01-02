"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#CreateCustomPluginRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.__string_max1024
    import capo_kafkaconnect.types.__string_min1_max128
    import capo_kafkaconnect.types.custom_plugin_content_type
    import capo_kafkaconnect.types.custom_plugin_location
    import capo_kafkaconnect.types.tags


class CreateCustomPluginRequest(TypedDict, closed=True):
    content_type: (
        "capo_kafkaconnect.types.custom_plugin_content_type.CustomPluginContentType"
    )
    """<p>The type of the plugin file.</p>"""
    description: NotRequired["capo_kafkaconnect.types.__string_max1024.__stringMax1024"]
    """<p>A summary description of the custom plugin.</p>"""
    location: "capo_kafkaconnect.types.custom_plugin_location.CustomPluginLocation"
    """<p>Information about the location of a custom plugin.</p>"""
    name: "capo_kafkaconnect.types.__string_min1_max128.__stringMin1Max128"
    """<p>The name of the custom plugin.</p>"""
    tags: NotRequired["capo_kafkaconnect.types.tags.Tags"]
    """<p>The tags you want to attach to the custom plugin.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateCustomPluginRequest) -> dict:
    out: dict = {}
    out["contentType"] = value["content_type"]
    if "description" in value:
        out["description"] = value["description"]
    import capo_kafkaconnect.types.custom_plugin_location

    out["location"] = capo_kafkaconnect.types.custom_plugin_location._serialize_json(
        value["location"]
    )
    out["name"] = value["name"]
    if "tags" in value:
        import capo_kafkaconnect.types.tags

        out["tags"] = capo_kafkaconnect.types.tags._serialize_json(value["tags"])
    return out
