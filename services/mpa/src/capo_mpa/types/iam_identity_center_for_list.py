"""Generated from Smithy shape ``com.amazonaws.mpa#IamIdentityCenterForList``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mpa.types.string


class IamIdentityCenterForList(TypedDict, closed=True):
    instance_arn: NotRequired["capo_mpa.types.string.String"]
    """<p>Amazon Resource Name (ARN) for the IAM Identity Center instance.</p>"""
    approval_portal_url: NotRequired["capo_mpa.types.string.String"]
    """<p>URL for the approval portal associated with the IAM Identity Center instance.</p>"""
    region: NotRequired["capo_mpa.types.string.String"]
    """<p>Amazon Web Services Region where the IAM Identity Center instance is located.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IamIdentityCenterForList:
    out: IamIdentityCenterForList = {}  # type: ignore[typeddict-item]
    if data.get("InstanceArn") is not None:
        out["instance_arn"] = data["InstanceArn"]
    if data.get("ApprovalPortalUrl") is not None:
        out["approval_portal_url"] = data["ApprovalPortalUrl"]
    if data.get("Region") is not None:
        out["region"] = data["Region"]
    return out
