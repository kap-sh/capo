"""Generated from Smithy shape ``com.amazonaws.xray#ResourceARNDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.string


class ResourceARNDetail(TypedDict, closed=True):
    arn: NotRequired["capo_xray.types.string.String"]
    """<p>The ARN of a corresponding resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceARNDetail:
    out: ResourceARNDetail = {}  # type: ignore[typeddict-item]
    if data.get("ARN") is not None:
        out["arn"] = data["ARN"]
    return out
