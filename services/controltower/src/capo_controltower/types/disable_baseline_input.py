"""Generated from Smithy shape ``com.amazonaws.controltower#DisableBaselineInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_controltower.types.arn


class DisableBaselineInput(TypedDict, closed=True):
    enabled_baseline_identifier: "capo_controltower.types.arn.Arn"
    """<p>Identifier of the <code>EnabledBaseline</code> resource to be deactivated, in ARN format.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DisableBaselineInput) -> dict:
    out: dict = {}
    out["enabledBaselineIdentifier"] = value["enabled_baseline_identifier"]
    return out
