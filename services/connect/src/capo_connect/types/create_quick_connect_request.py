"""Generated from Smithy shape ``com.amazonaws.connect#CreateQuickConnectRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.instance_id
    import capo_connect.types.quick_connect_config
    import capo_connect.types.quick_connect_description
    import capo_connect.types.quick_connect_name
    import capo_connect.types.tag_map


class CreateQuickConnectRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    name: "capo_connect.types.quick_connect_name.QuickConnectName"
    """<p>A unique name of the quick connect.</p>"""
    description: NotRequired[
        "capo_connect.types.quick_connect_description.QuickConnectDescription"
    ]
    """<p>The description of the quick connect.</p>"""
    quick_connect_config: "capo_connect.types.quick_connect_config.QuickConnectConfig"
    """<p>Configuration settings for the quick connect.</p>"""
    tags: NotRequired["capo_connect.types.tag_map.TagMap"]
    """<p>The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1", "key2":"value2"} }.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateQuickConnectRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    import capo_connect.types.quick_connect_config

    out["QuickConnectConfig"] = capo_connect.types.quick_connect_config._serialize_json(
        value["quick_connect_config"]
    )
    if "tags" in value:
        import capo_connect.types.tag_map

        out["Tags"] = capo_connect.types.tag_map._serialize_json(value["tags"])
    return out
