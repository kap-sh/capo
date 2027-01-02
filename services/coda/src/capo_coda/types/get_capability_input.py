"""Generated from Smithy shape ``com.amazonaws.coda#GetCapabilityInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_coda.types.capability_arn


class GetCapabilityInput(TypedDict, closed=True):
    capability_arn: "capo_coda.types.capability_arn.CapabilityArn"
    """<p>The ARN of the capability to return.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetCapabilityInput) -> dict:
    out: dict = {}
    out["CapabilityArn"] = value["capability_arn"]
    return out
