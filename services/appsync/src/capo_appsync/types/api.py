"""Generated from Smithy shape ``com.amazonaws.appsync#Api``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.api_name
    import capo_appsync.types.boolean
    import capo_appsync.types.event_config
    import capo_appsync.types.map_of_string_to_string
    import capo_appsync.types.owner_contact
    import capo_appsync.types.string
    import capo_appsync.types.tag_map
    import capo_appsync.types.timestamp


class Api(TypedDict, closed=True):
    api_id: NotRequired["capo_appsync.types.string.String"]
    """<p>The <code>Api</code> ID.</p>"""
    name: NotRequired["capo_appsync.types.api_name.ApiName"]
    """<p>The name of the <code>Api</code>.</p>"""
    owner_contact: NotRequired["capo_appsync.types.owner_contact.OwnerContact"]
    """<p>The owner contact information for the <code>Api</code> </p>"""
    tags: NotRequired["capo_appsync.types.tag_map.TagMap"]
    dns: NotRequired["capo_appsync.types.map_of_string_to_string.MapOfStringToString"]
    """<p>The DNS records for the API. This will include an HTTP and a real-time endpoint.</p>"""
    api_arn: NotRequired["capo_appsync.types.string.String"]
    """<p>The Amazon Resource Name (ARN) for the <code>Api</code>.</p>"""
    created: NotRequired["capo_appsync.types.timestamp.Timestamp"]
    """<p>The date and time that the <code>Api</code> was created.</p>"""
    xray_enabled: "capo_appsync.types.boolean.Boolean"
    """<p>A flag indicating whether to use X-Ray tracing for this <code>Api</code>.</p>"""
    waf_web_acl_arn: NotRequired["capo_appsync.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the WAF web access control list (web ACL) associated with this <code>Api</code>, if one exists.</p>"""
    event_config: NotRequired["capo_appsync.types.event_config.EventConfig"]
    """<p>The Event API configuration. This includes the default authorization configuration for connecting, publishing, and subscribing to an Event API.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Api:
    out: Api = {}  # type: ignore[typeddict-item]
    if data.get("apiId") is not None:
        out["api_id"] = data["apiId"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("ownerContact") is not None:
        out["owner_contact"] = data["ownerContact"]
    if data.get("tags") is not None:
        import capo_appsync.types.tag_map

        out["tags"] = capo_appsync.types.tag_map._deserialize_json(data["tags"])
    if data.get("dns") is not None:
        import capo_appsync.types.map_of_string_to_string

        out["dns"] = capo_appsync.types.map_of_string_to_string._deserialize_json(
            data["dns"]
        )
    if data.get("apiArn") is not None:
        out["api_arn"] = data["apiArn"]
    if data.get("created") is not None:
        import capo_appsync.types.timestamp

        out["created"] = capo_appsync.types.timestamp._deserialize_json(data["created"])
    if data.get("xrayEnabled") is not None:
        out["xray_enabled"] = data["xrayEnabled"]
    else:
        out["xray_enabled"] = False
    if data.get("wafWebAclArn") is not None:
        out["waf_web_acl_arn"] = data["wafWebAclArn"]
    if data.get("eventConfig") is not None:
        import capo_appsync.types.event_config

        out["event_config"] = capo_appsync.types.event_config._deserialize_json(
            data["eventConfig"]
        )
    return out
