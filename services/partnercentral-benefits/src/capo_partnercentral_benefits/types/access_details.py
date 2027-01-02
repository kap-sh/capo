"""Generated from Smithy shape ``com.amazonaws.partnercentralbenefits#AccessDetails``."""

from typing_extensions import NotRequired, TypedDict


class AccessDetails(TypedDict, closed=True):
    description: NotRequired["str"]
    """<p>A description of the access privileges or permissions granted by this benefit.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> AccessDetails:
    out: AccessDetails = {}  # type: ignore[typeddict-item]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    return out
