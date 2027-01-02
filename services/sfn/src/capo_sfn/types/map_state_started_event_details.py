"""Generated from Smithy shape ``com.amazonaws.sfn#MapStateStartedEventDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sfn.types.unsigned_integer


class MapStateStartedEventDetails(TypedDict, closed=True):
    length: "capo_sfn.types.unsigned_integer.UnsignedInteger"
    """<p>The size of the array for Map state iterations.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> MapStateStartedEventDetails:
    out: MapStateStartedEventDetails = {}  # type: ignore[typeddict-item]
    if data.get("length") is not None:
        out["length"] = data["length"]
    else:
        out["length"] = 0
    return out
