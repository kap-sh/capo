"""Generated from Smithy shape ``com.amazonaws.assurance#DeregisterOrganizationDelegatedAdminOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.aws_account_id
    import capo_assurance.types.organization_id


class DeregisterOrganizationDelegatedAdminOutput(TypedDict, closed=True):
    account_id: "capo_assurance.types.aws_account_id.AwsAccountId"
    """<p>The account ID that was deregistered.</p>"""
    organization_id: "capo_assurance.types.organization_id.OrganizationId"
    """<p>The ID of the organization that AWS Assurance removed the delegated administrator from.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeregisterOrganizationDelegatedAdminOutput) -> dict:
    out: dict = {}
    out["accountId"] = value["account_id"]
    out["organizationId"] = value["organization_id"]
    return out


def deserialize_cbor(data: dict) -> DeregisterOrganizationDelegatedAdminOutput:
    out: DeregisterOrganizationDelegatedAdminOutput = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    else:
        out["account_id"] = ""
    if data.get("organizationId") is not None:
        out["organization_id"] = data["organizationId"]
    else:
        out["organization_id"] = ""
    return out
