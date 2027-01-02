"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ZipUploadRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.digest


class ZipUploadRequest(TypedDict, closed=True):
    digest: "capo_amplifygen3.types.digest.Digest"
    """<p>The digest of the uploaded .zip file.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ZipUploadRequest) -> dict:
    out: dict = {}
    out["Digest"] = value["digest"]
    return out
