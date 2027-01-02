"""Generated from Smithy shape ``com.amazonaws.kendra#SalesforceKnowledgeArticleStateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.salesforce_knowledge_article_state

SalesforceKnowledgeArticleStateList: TypeAlias = list[
    "capo_kendra.types.salesforce_knowledge_article_state.SalesforceKnowledgeArticleState"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SalesforceKnowledgeArticleStateList) -> list:
    import capo_kendra.types.salesforce_knowledge_article_state

    out: list = []
    for item in value:
        out.append(
            capo_kendra.types.salesforce_knowledge_article_state._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> SalesforceKnowledgeArticleStateList:
    import capo_kendra.types.salesforce_knowledge_article_state

    out: SalesforceKnowledgeArticleStateList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kendra.types.salesforce_knowledge_article_state._deserialize_aws_json_1_1(
                item
            )
        )
    return out
