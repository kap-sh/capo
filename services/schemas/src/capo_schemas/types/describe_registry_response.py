"""Generated from Smithy shape ``com.amazonaws.schemas#DescribeRegistryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_schemas.types.__string
    import capo_schemas.types.tags


class DescribeRegistryResponse(TypedDict, closed=True):
    description: NotRequired["capo_schemas.types.__string.__string"]
    """<p>The description of the registry.</p>"""
    registry_arn: NotRequired["capo_schemas.types.__string.__string"]
    """<p>The ARN of the registry.</p>"""
    registry_name: NotRequired["capo_schemas.types.__string.__string"]
    """<p>The name of the registry.</p>"""
    tags: NotRequired["capo_schemas.types.tags.Tags"]
    """<p>Tags associated with the registry.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeRegistryResponse:
    out: DescribeRegistryResponse = {}  # type: ignore[typeddict-item]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("RegistryArn") is not None:
        out["registry_arn"] = data["RegistryArn"]
    if data.get("RegistryName") is not None:
        out["registry_name"] = data["RegistryName"]
    if data.get("tags") is not None:
        import capo_schemas.types.tags

        out["tags"] = capo_schemas.types.tags._deserialize_json(data["tags"])
    return out
