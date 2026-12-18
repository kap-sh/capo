"""Generated from Smithy shape ``com.amazonaws.ssmincidents#GetResponsePlanInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm_incidents.types.arn


class GetResponsePlanInput(TypedDict, closed=True):
    arn: "capo_ssm_incidents.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the response plan.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetResponsePlanInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetResponsePlanInput:
    out: GetResponsePlanInput = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    return out
