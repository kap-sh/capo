"""Generated from Smithy shape ``com.amazonaws.bedrock#TrustedAccessResolutionContext``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.account_id
    import capo_bedrock.types.project_arn


class TrustedAccessResolutionContext(TypedDict, closed=True):
    account_id: "capo_bedrock.types.account_id.AccountId"
    """<p>AWS account for which the program status was resolved, including applicable organization settings.</p>"""
    project_arn: NotRequired["capo_bedrock.types.project_arn.ProjectArn"]
    """<p>The canonical ARN of the authorized named project for which participation was resolved. Omitted when the request has no project context.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: TrustedAccessResolutionContext) -> dict:
    out: dict = {}
    out["accountId"] = value["account_id"]
    if "project_arn" in value:
        out["projectArn"] = value["project_arn"]
    return out


def deserialize_json(data: dict) -> TrustedAccessResolutionContext:
    out: TrustedAccessResolutionContext = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    else:
        out["account_id"] = ""
    if data.get("projectArn") is not None:
        out["project_arn"] = data["projectArn"]
    return out
