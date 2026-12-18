"""Generated from Smithy shape ``com.amazonaws.entityresolution#GetPolicyInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_entityresolution.types.venice_global_arn


class GetPolicyInput(TypedDict, closed=True):
    arn: "capo_entityresolution.types.venice_global_arn.VeniceGlobalArn"
    """<p>The Amazon Resource Name (ARN) of the resource for which the policy need to be returned.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetPolicyInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetPolicyInput:
    out: GetPolicyInput = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    return out
