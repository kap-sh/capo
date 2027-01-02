"""Generated from Smithy shape ``com.amazonaws.controltower#GetBaselineInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_controltower.types.baseline_arn


class GetBaselineInput(TypedDict, closed=True):
    baseline_identifier: "capo_controltower.types.baseline_arn.BaselineArn"
    """<p>The ARN of the <code>Baseline</code> resource to be retrieved.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetBaselineInput) -> dict:
    out: dict = {}
    out["baselineIdentifier"] = value["baseline_identifier"]
    return out
