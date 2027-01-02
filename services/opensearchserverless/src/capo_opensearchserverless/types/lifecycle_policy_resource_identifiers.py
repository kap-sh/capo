"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#LifecyclePolicyResourceIdentifiers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearchserverless.types.lifecycle_policy_resource_identifier

LifecyclePolicyResourceIdentifiers: TypeAlias = list[
    "capo_opensearchserverless.types.lifecycle_policy_resource_identifier.LifecyclePolicyResourceIdentifier"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: LifecyclePolicyResourceIdentifiers) -> list:
    import capo_opensearchserverless.types.lifecycle_policy_resource_identifier

    out: list = []
    for item in value:
        out.append(
            capo_opensearchserverless.types.lifecycle_policy_resource_identifier._serialize_aws_json_1_0(
                item
            )
        )
    return out
