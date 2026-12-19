"""Generated from Smithy shape ``com.amazonaws.coda#DeleteCapabilityInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.capability_arn
    import capo_coda.types.client_token


class DeleteCapabilityInput(TypedDict, closed=True):
    client_token: NotRequired["capo_coda.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""
    capability_arn: "capo_coda.types.capability_arn.CapabilityArn"
    """<p>The ARN of the capability to delete.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: DeleteCapabilityInput) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    out["CapabilityArn"] = value["capability_arn"]
    return out


def deserialize_aws_json_1_0(data: dict) -> DeleteCapabilityInput:
    out: DeleteCapabilityInput = {}  # type: ignore[typeddict-item]
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    if data.get("CapabilityArn") is not None:
        out["capability_arn"] = data["CapabilityArn"]
    else:
        out["capability_arn"] = ""
    return out
