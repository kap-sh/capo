"""Generated from Smithy shape ``com.amazonaws.apigateway#Resource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.map_of_method
    import capo_api_gateway.types.string


class Resource(TypedDict, closed=True):
    id: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The resource's identifier.</p>"""
    parent_id: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The parent resource's identifier.</p>"""
    path_part: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The last path segment for this resource.</p>"""
    path: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The full path for this resource.</p>"""
    resource_methods: NotRequired["capo_api_gateway.types.map_of_method.MapOfMethod"]
    """<p>Gets an API resource's method of a given HTTP verb.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Resource:
    out: Resource = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("parentId") is not None:
        out["parent_id"] = data["parentId"]
    if data.get("pathPart") is not None:
        out["path_part"] = data["pathPart"]
    if data.get("path") is not None:
        out["path"] = data["path"]
    if data.get("resourceMethods") is not None:
        import capo_api_gateway.types.map_of_method

        out["resource_methods"] = (
            capo_api_gateway.types.map_of_method._deserialize_json(
                data["resourceMethods"]
            )
        )
    return out
