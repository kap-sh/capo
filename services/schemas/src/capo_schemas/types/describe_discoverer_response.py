"""Generated from Smithy shape ``com.amazonaws.schemas#DescribeDiscovererResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_schemas.types.__boolean
    import capo_schemas.types.__string
    import capo_schemas.types.discoverer_state
    import capo_schemas.types.tags


class DescribeDiscovererResponse(TypedDict, closed=True):
    description: NotRequired["capo_schemas.types.__string.__string"]
    """<p>The description of the discoverer.</p>"""
    discoverer_arn: NotRequired["capo_schemas.types.__string.__string"]
    """<p>The ARN of the discoverer.</p>"""
    discoverer_id: NotRequired["capo_schemas.types.__string.__string"]
    """<p>The ID of the discoverer.</p>"""
    source_arn: NotRequired["capo_schemas.types.__string.__string"]
    """<p>The ARN of the event bus.</p>"""
    state: NotRequired["capo_schemas.types.discoverer_state.DiscovererState"]
    """<p>The state of the discoverer.</p>"""
    cross_account: NotRequired["capo_schemas.types.__boolean.__boolean"]
    """<p>The Status if the discoverer will discover schemas from events sent from another account.</p>"""
    tags: NotRequired["capo_schemas.types.tags.Tags"]
    """<p>Tags associated with the resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeDiscovererResponse:
    out: DescribeDiscovererResponse = {}  # type: ignore[typeddict-item]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("DiscovererArn") is not None:
        out["discoverer_arn"] = data["DiscovererArn"]
    if data.get("DiscovererId") is not None:
        out["discoverer_id"] = data["DiscovererId"]
    if data.get("SourceArn") is not None:
        out["source_arn"] = data["SourceArn"]
    if data.get("State") is not None:
        import capo_schemas.types.discoverer_state

        out["state"] = capo_schemas.types.discoverer_state._deserialize_json(
            data["State"]
        )
    if data.get("CrossAccount") is not None:
        out["cross_account"] = data["CrossAccount"]
    if data.get("tags") is not None:
        import capo_schemas.types.tags

        out["tags"] = capo_schemas.types.tags._deserialize_json(data["tags"])
    return out
