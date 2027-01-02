"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#GetCompositionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ivs_realtime.types.composition_arn


class GetCompositionRequest(TypedDict, closed=True):
    arn: "capo_ivs_realtime.types.composition_arn.CompositionArn"
    """<p>ARN of the Composition resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetCompositionRequest) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    return out
