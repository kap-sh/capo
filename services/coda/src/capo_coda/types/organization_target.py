"""Generated from Smithy shape ``com.amazonaws.coda#OrganizationTarget``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_coda.types.account_id


class OrganizationTarget(TypedDict, closed=True):
    management_account_id: "capo_coda.types.account_id.AccountId"
    """<p>The account ID of the organization's management account. The delegation can be accepted only from this account.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: OrganizationTarget) -> dict:
    out: dict = {}
    out["ManagementAccountId"] = value["management_account_id"]
    return out


def _deserialize_aws_json_1_0(data: dict) -> OrganizationTarget:
    out: OrganizationTarget = {}  # type: ignore[typeddict-item]
    if data.get("ManagementAccountId") is not None:
        out["management_account_id"] = data["ManagementAccountId"]
    else:
        out["management_account_id"] = ""
    return out
