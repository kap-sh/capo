"""Generated from Smithy shape ``com.amazonaws.verifiedpermissions#PolicyStoreAliasFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_verifiedpermissions.types.policy_store_id


class PolicyStoreAliasFilter(TypedDict, closed=True):
    policy_store_id: NotRequired[
        "capo_verifiedpermissions.types.policy_store_id.PolicyStoreId"
    ]
    """<p>The ID of the policy store to filter by. Only policy store aliases associated with this policy store are returned.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: PolicyStoreAliasFilter) -> dict:
    out: dict = {}
    if "policy_store_id" in value:
        out["policyStoreId"] = value["policy_store_id"]
    return out
