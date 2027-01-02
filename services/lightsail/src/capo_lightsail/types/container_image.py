"""Generated from Smithy shape ``com.amazonaws.lightsail#ContainerImage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.iso_date
    import capo_lightsail.types.string


class ContainerImage(TypedDict, closed=True):
    image: NotRequired["capo_lightsail.types.string.string"]
    """<p>The name of the container image.</p>"""
    digest: NotRequired["capo_lightsail.types.string.string"]
    """<p>The digest of the container image.</p>"""
    created_at: NotRequired["capo_lightsail.types.iso_date.IsoDate"]
    """<p>The timestamp when the container image was created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ContainerImage:
    out: ContainerImage = {}  # type: ignore[typeddict-item]
    if data.get("image") is not None:
        out["image"] = data["image"]
    if data.get("digest") is not None:
        out["digest"] = data["digest"]
    if data.get("createdAt") is not None:
        import capo_lightsail.types.iso_date

        out["created_at"] = capo_lightsail.types.iso_date._deserialize_aws_json_1_1(
            data["createdAt"]
        )
    return out
