"""Generated from Smithy shape ``com.amazonaws.codaaccess#IssueGrantContextInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_coda_access.types.access_group_arn
    import capo_coda_access.types.capability_grant_arn


class IssueGrantContextInput(TypedDict, closed=True):
    access_group_arn: "capo_coda_access.types.access_group_arn.AccessGroupArn"
    """<p>The ARN of the access group to issue the grant context for.</p>"""
    capability_grant_arn: (
        "capo_coda_access.types.capability_grant_arn.CapabilityGrantArn"
    )
    """<p>The ARN of the capability grant to issue the grant context for.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: IssueGrantContextInput) -> dict:
    out: dict = {}
    out["AccessGroupArn"] = value["access_group_arn"]
    out["CapabilityGrantArn"] = value["capability_grant_arn"]
    return out
