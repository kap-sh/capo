"""Generated from Smithy shape ``com.amazonaws.servicecatalogappregistry#ResourceDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog_appregistry.types.tag_value


class ResourceDetails(TypedDict, closed=True):
    tag_value: NotRequired["capo_service_catalog_appregistry.types.tag_value.TagValue"]
    """<p>The value of the tag.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceDetails:
    out: ResourceDetails = {}  # type: ignore[typeddict-item]
    if data.get("tagValue") is not None:
        out["tag_value"] = data["tagValue"]
    return out
