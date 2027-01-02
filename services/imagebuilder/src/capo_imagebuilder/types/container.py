"""Generated from Smithy shape ``com.amazonaws.imagebuilder#Container``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.non_empty_string
    import capo_imagebuilder.types.string_list


class Container(TypedDict, closed=True):
    region: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>Containers and container images are Region-specific. This is the Region context for the container.</p>"""
    image_uris: NotRequired["capo_imagebuilder.types.string_list.StringList"]
    """<p>A list of URIs for containers created in the context Region.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Container:
    out: Container = {}  # type: ignore[typeddict-item]
    if data.get("region") is not None:
        out["region"] = data["region"]
    if data.get("imageUris") is not None:
        import capo_imagebuilder.types.string_list

        out["image_uris"] = capo_imagebuilder.types.string_list._deserialize_json(
            data["imageUris"]
        )
    return out
