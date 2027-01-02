"""Generated from Smithy shape ``com.amazonaws.controltower#GetEnabledBaselineInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_controltower.types.arn


class GetEnabledBaselineInput(TypedDict, closed=True):
    enabled_baseline_identifier: "capo_controltower.types.arn.Arn"
    """<p>Identifier of the <code>EnabledBaseline</code> resource to be retrieved, in ARN format.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetEnabledBaselineInput) -> dict:
    out: dict = {}
    out["enabledBaselineIdentifier"] = value["enabled_baseline_identifier"]
    return out
