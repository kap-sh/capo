"""Generated from Smithy shape ``com.amazonaws.ssoadmin#CustomerManagedPolicyReferenceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sso_admin.types.customer_managed_policy_reference

CustomerManagedPolicyReferenceList: TypeAlias = list[
    "capo_sso_admin.types.customer_managed_policy_reference.CustomerManagedPolicyReference"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CustomerManagedPolicyReferenceList:
    import capo_sso_admin.types.customer_managed_policy_reference

    out: CustomerManagedPolicyReferenceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sso_admin.types.customer_managed_policy_reference._deserialize_aws_json_1_1(
                item
            )
        )
    return out
