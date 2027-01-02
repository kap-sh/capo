"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#DocumentAclGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.document_acl_group

DocumentAclGroupList: TypeAlias = list[
    "capo_bedrock_agent_runtime.types.document_acl_group.DocumentAclGroup"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DocumentAclGroupList:
    import capo_bedrock_agent_runtime.types.document_acl_group

    out: DocumentAclGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agent_runtime.types.document_acl_group._deserialize_json(item)
        )
    return out
