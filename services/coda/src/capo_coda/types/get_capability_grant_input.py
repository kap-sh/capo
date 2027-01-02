"""Generated from Smithy shape ``com.amazonaws.coda#GetCapabilityGrantInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_coda.types.capability_grant_arn


class GetCapabilityGrantInput(TypedDict, closed=True):
    capability_grant_arn: "capo_coda.types.capability_grant_arn.CapabilityGrantArn"
    """<p>The ARN of the capability grant to return.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetCapabilityGrantInput) -> dict:
    out: dict = {}
    out["CapabilityGrantArn"] = value["capability_grant_arn"]
    return out
