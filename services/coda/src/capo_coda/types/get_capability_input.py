"""Generated from Smithy shape ``com.amazonaws.coda#GetCapabilityInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_coda.types.capability_arn


class GetCapabilityInput(TypedDict, closed=True):
    capability_arn: "capo_coda.types.capability_arn.CapabilityArn"
    """<p>The ARN of the capability to return.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetCapabilityInput) -> dict:
    out: dict = {}
    out["CapabilityArn"] = value["capability_arn"]
    return out


def deserialize_aws_json_1_0(data: dict) -> GetCapabilityInput:
    out: GetCapabilityInput = {}  # type: ignore[typeddict-item]
    if data.get("CapabilityArn") is not None:
        out["capability_arn"] = data["CapabilityArn"]
    else:
        out["capability_arn"] = ""
    return out
