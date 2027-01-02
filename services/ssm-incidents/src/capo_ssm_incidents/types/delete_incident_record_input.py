"""Generated from Smithy shape ``com.amazonaws.ssmincidents#DeleteIncidentRecordInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm_incidents.types.arn


class DeleteIncidentRecordInput(TypedDict, closed=True):
    arn: "capo_ssm_incidents.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the incident record you are deleting.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteIncidentRecordInput) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    return out
