"""Generated from Smithy shape ``com.amazonaws.assurance#DeregisterOrganizationDelegatedAdminInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.aws_account_id


class DeregisterOrganizationDelegatedAdminInput(TypedDict, closed=True):
    account_id: "capo_assurance.types.aws_account_id.AwsAccountId"
    """<p>The 12-digit AWS account ID of the delegated administrator to deregister. Must currently be registered as a delegated administrator for AWS Assurance in the caller's organization.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeregisterOrganizationDelegatedAdminInput) -> dict:
    out: dict = {}
    out["accountId"] = value["account_id"]
    return out


def deserialize_cbor(data: dict) -> DeregisterOrganizationDelegatedAdminInput:
    out: DeregisterOrganizationDelegatedAdminInput = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    else:
        out["account_id"] = ""
    return out
