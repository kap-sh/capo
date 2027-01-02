"""Generated from Smithy shape ``com.amazonaws.ssmincidents#GetIncidentRecordInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm_incidents.types.arn


class GetIncidentRecordInput(TypedDict, closed=True):
    arn: "capo_ssm_incidents.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the incident record.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetIncidentRecordInput) -> dict:
    out: dict = {}
    return out
