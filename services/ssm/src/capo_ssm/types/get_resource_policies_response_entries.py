"""Generated from Smithy shape ``com.amazonaws.ssm#GetResourcePoliciesResponseEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.get_resource_policies_response_entry

GetResourcePoliciesResponseEntries: TypeAlias = list[
    "capo_ssm.types.get_resource_policies_response_entry.GetResourcePoliciesResponseEntry"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> GetResourcePoliciesResponseEntries:
    import capo_ssm.types.get_resource_policies_response_entry

    out: GetResourcePoliciesResponseEntries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm.types.get_resource_policies_response_entry._deserialize_aws_json_1_1(
                item
            )
        )
    return out
