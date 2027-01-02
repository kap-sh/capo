"""Generated from Smithy shape ``com.amazonaws.groundstation#AntennaDemodDecodeDetails``."""

from typing_extensions import NotRequired, TypedDict


class AntennaDemodDecodeDetails(TypedDict, closed=True):
    output_node: NotRequired["str"]
    """<p>Name of an antenna demod decode output node used in a contact.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AntennaDemodDecodeDetails:
    out: AntennaDemodDecodeDetails = {}  # type: ignore[typeddict-item]
    if data.get("outputNode") is not None:
        out["output_node"] = data["outputNode"]
    return out
