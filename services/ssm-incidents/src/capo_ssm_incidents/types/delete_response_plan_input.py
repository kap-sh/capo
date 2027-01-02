"""Generated from Smithy shape ``com.amazonaws.ssmincidents#DeleteResponsePlanInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm_incidents.types.arn


class DeleteResponsePlanInput(TypedDict, closed=True):
    arn: "capo_ssm_incidents.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the response plan.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteResponsePlanInput) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    return out
