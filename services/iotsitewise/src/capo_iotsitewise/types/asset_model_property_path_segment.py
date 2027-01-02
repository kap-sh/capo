"""Generated from Smithy shape ``com.amazonaws.iotsitewise#AssetModelPropertyPathSegment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.id
    import capo_iotsitewise.types.name


class AssetModelPropertyPathSegment(TypedDict, closed=True):
    id: NotRequired["capo_iotsitewise.types.id.ID"]
    """<p>The ID of the path segment.</p>"""
    name: NotRequired["capo_iotsitewise.types.name.Name"]
    """<p>The name of the path segment.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AssetModelPropertyPathSegment) -> dict:
    out: dict = {}
    if "id" in value:
        out["id"] = value["id"]
    if "name" in value:
        out["name"] = value["name"]
    return out


def _deserialize_json(data: dict) -> AssetModelPropertyPathSegment:
    out: AssetModelPropertyPathSegment = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    return out
