"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#CodegenJobAsset``."""

from typing_extensions import NotRequired, TypedDict


class CodegenJobAsset(TypedDict, closed=True):
    download_url: NotRequired["str"]
    """<p>The URL to use to access the asset.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CodegenJobAsset:
    out: CodegenJobAsset = {}  # type: ignore[typeddict-item]
    if data.get("downloadUrl") is not None:
        out["download_url"] = data["downloadUrl"]
    return out
