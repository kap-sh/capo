"""Generated from Smithy shape ``com.amazonaws.odb#GiVersionSummary``."""

from typing_extensions import NotRequired, TypedDict


class GiVersionSummary(TypedDict, closed=True):
    version: NotRequired["str"]
    """<p>The GI software version.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GiVersionSummary:
    out: GiVersionSummary = {}  # type: ignore[typeddict-item]
    if data.get("version") is not None:
        out["version"] = data["version"]
    return out
