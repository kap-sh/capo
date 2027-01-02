"""Generated from Smithy shape ``com.amazonaws.networkmanager#Link``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.bandwidth
    import capo_networkmanager.types.constrained_string
    import capo_networkmanager.types.date_time
    import capo_networkmanager.types.global_network_id
    import capo_networkmanager.types.link_arn
    import capo_networkmanager.types.link_id
    import capo_networkmanager.types.link_state
    import capo_networkmanager.types.site_id
    import capo_networkmanager.types.tag_list


class Link(TypedDict, closed=True):
    link_id: NotRequired["capo_networkmanager.types.link_id.LinkId"]
    """<p>The ID of the link.</p>"""
    link_arn: NotRequired["capo_networkmanager.types.link_arn.LinkArn"]
    """<p>The Amazon Resource Name (ARN) of the link.</p>"""
    global_network_id: NotRequired[
        "capo_networkmanager.types.global_network_id.GlobalNetworkId"
    ]
    """<p>The ID of the global network.</p>"""
    site_id: NotRequired["capo_networkmanager.types.site_id.SiteId"]
    """<p>The ID of the site.</p>"""
    description: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>The description of the link.</p>"""
    type: NotRequired["capo_networkmanager.types.constrained_string.ConstrainedString"]
    """<p>The type of the link.</p>"""
    bandwidth: NotRequired["capo_networkmanager.types.bandwidth.Bandwidth"]
    """<p>The bandwidth for the link.</p>"""
    provider: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>The provider of the link.</p>"""
    created_at: NotRequired["capo_networkmanager.types.date_time.DateTime"]
    """<p>The date and time that the link was created.</p>"""
    state: NotRequired["capo_networkmanager.types.link_state.LinkState"]
    """<p>The state of the link.</p>"""
    tags: NotRequired["capo_networkmanager.types.tag_list.TagList"]
    """<p>The tags for the link.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Link:
    out: Link = {}  # type: ignore[typeddict-item]
    if data.get("LinkId") is not None:
        out["link_id"] = data["LinkId"]
    if data.get("LinkArn") is not None:
        out["link_arn"] = data["LinkArn"]
    if data.get("GlobalNetworkId") is not None:
        out["global_network_id"] = data["GlobalNetworkId"]
    if data.get("SiteId") is not None:
        out["site_id"] = data["SiteId"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("Bandwidth") is not None:
        import capo_networkmanager.types.bandwidth

        out["bandwidth"] = capo_networkmanager.types.bandwidth._deserialize_json(
            data["Bandwidth"]
        )
    if data.get("Provider") is not None:
        out["provider"] = data["Provider"]
    if data.get("CreatedAt") is not None:
        import capo_networkmanager.types.date_time

        out["created_at"] = capo_networkmanager.types.date_time._deserialize_json(
            data["CreatedAt"]
        )
    if data.get("State") is not None:
        import capo_networkmanager.types.link_state

        out["state"] = capo_networkmanager.types.link_state._deserialize_json(
            data["State"]
        )
    if data.get("Tags") is not None:
        import capo_networkmanager.types.tag_list

        out["tags"] = capo_networkmanager.types.tag_list._deserialize_json(data["Tags"])
    return out
