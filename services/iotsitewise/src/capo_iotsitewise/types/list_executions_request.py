"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ListExecutionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.id
    import capo_iotsitewise.types.max_results
    import capo_iotsitewise.types.name
    import capo_iotsitewise.types.next_token
    import capo_iotsitewise.types.resolve_to_resource_type
    import capo_iotsitewise.types.target_resource_type


class ListExecutionsRequest(TypedDict, closed=True):
    target_resource_type: (
        "capo_iotsitewise.types.target_resource_type.TargetResourceType"
    )
    """<p>The type of the target resource.</p>"""
    target_resource_id: "capo_iotsitewise.types.id.ID"
    """<p>The ID of the target resource.</p>"""
    resolve_to_resource_type: NotRequired[
        "capo_iotsitewise.types.resolve_to_resource_type.ResolveToResourceType"
    ]
    """<p>The type of the resolved resource.</p>"""
    resolve_to_resource_id: NotRequired["capo_iotsitewise.types.id.ID"]
    """<p>The ID of the resolved resource.</p>"""
    next_token: NotRequired["capo_iotsitewise.types.next_token.NextToken"]
    """<p>The token used for the next set of paginated results.</p>"""
    max_results: NotRequired["capo_iotsitewise.types.max_results.MaxResults"]
    """<p>The maximum number of results returned for each paginated request.</p>"""
    action_type: NotRequired["capo_iotsitewise.types.name.Name"]
    """<p>The type of action exectued.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListExecutionsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListExecutionsRequest:
    out: ListExecutionsRequest = {}  # type: ignore[typeddict-item]
    if data.get("targetResourceType") is not None:
        import capo_iotsitewise.types.target_resource_type

        out["target_resource_type"] = (
            capo_iotsitewise.types.target_resource_type.deserialize_json(
                data["targetResourceType"]
            )
        )
    else:
        import typing

        out["target_resource_type"] = typing.cast(
            "capo_iotsitewise.types.target_resource_type.TargetResourceType", ""
        )
    if data.get("targetResourceId") is not None:
        out["target_resource_id"] = data["targetResourceId"]
    else:
        out["target_resource_id"] = ""
    if data.get("resolveToResourceType") is not None:
        import capo_iotsitewise.types.resolve_to_resource_type

        out["resolve_to_resource_type"] = (
            capo_iotsitewise.types.resolve_to_resource_type.deserialize_json(
                data["resolveToResourceType"]
            )
        )
    if data.get("resolveToResourceId") is not None:
        out["resolve_to_resource_id"] = data["resolveToResourceId"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("actionType") is not None:
        out["action_type"] = data["actionType"]
    return out
