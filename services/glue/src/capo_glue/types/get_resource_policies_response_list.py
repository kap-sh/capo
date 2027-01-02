"""Generated from Smithy shape ``com.amazonaws.glue#GetResourcePoliciesResponseList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.glue_policy

GetResourcePoliciesResponseList: TypeAlias = list[
    "capo_glue.types.glue_policy.GluePolicy"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> GetResourcePoliciesResponseList:
    import capo_glue.types.glue_policy

    out: GetResourcePoliciesResponseList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.glue_policy._deserialize_aws_json_1_1(item))
    return out
