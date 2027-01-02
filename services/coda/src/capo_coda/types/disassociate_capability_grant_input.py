"""Generated from Smithy shape ``com.amazonaws.coda#DisassociateCapabilityGrantInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.access_group_arn
    import capo_coda.types.capability_grant_arn
    import capo_coda.types.client_token


class DisassociateCapabilityGrantInput(TypedDict, closed=True):
    client_token: NotRequired["capo_coda.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""
    access_group_arn: "capo_coda.types.access_group_arn.AccessGroupArn"
    """<p>The ARN of the access group to disassociate the capability grant from.</p>"""
    capability_grant_arn: "capo_coda.types.capability_grant_arn.CapabilityGrantArn"
    """<p>The ARN of the capability grant to disassociate.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DisassociateCapabilityGrantInput) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    out["AccessGroupArn"] = value["access_group_arn"]
    out["CapabilityGrantArn"] = value["capability_grant_arn"]
    return out
