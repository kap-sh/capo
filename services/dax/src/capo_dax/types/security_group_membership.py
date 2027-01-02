"""Generated from Smithy shape ``com.amazonaws.dax#SecurityGroupMembership``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dax.types.string


class SecurityGroupMembership(TypedDict, closed=True):
    security_group_identifier: NotRequired["capo_dax.types.string.String"]
    """<p>The unique ID for this security group.</p>"""
    status: NotRequired["capo_dax.types.string.String"]
    """<p>The status of this security group.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SecurityGroupMembership:
    out: SecurityGroupMembership = {}  # type: ignore[typeddict-item]
    if data.get("SecurityGroupIdentifier") is not None:
        out["security_group_identifier"] = data["SecurityGroupIdentifier"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    return out
