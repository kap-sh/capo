"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#DocumentAclConditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.document_acl_condition

DocumentAclConditionList: TypeAlias = list[
    "capo_bedrock_agent_runtime.types.document_acl_condition.DocumentAclCondition"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DocumentAclConditionList:
    import capo_bedrock_agent_runtime.types.document_acl_condition

    out: DocumentAclConditionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agent_runtime.types.document_acl_condition._deserialize_json(
                item
            )
        )
    return out
