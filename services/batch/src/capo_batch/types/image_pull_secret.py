"""Generated from Smithy shape ``com.amazonaws.batch#ImagePullSecret``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.string


class ImagePullSecret(TypedDict, closed=True):
    name: NotRequired["capo_batch.types.string.String"]
    """<p>Provides a unique identifier for the <code>ImagePullSecret</code>. This object is required when <code>EksPodProperties$imagePullSecrets</code> is used.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ImagePullSecret) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    return out


def _deserialize_json(data: dict) -> ImagePullSecret:
    out: ImagePullSecret = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    return out
