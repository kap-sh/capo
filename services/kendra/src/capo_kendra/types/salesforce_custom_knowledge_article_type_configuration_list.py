"""Generated from Smithy shape ``com.amazonaws.kendra#SalesforceCustomKnowledgeArticleTypeConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.salesforce_custom_knowledge_article_type_configuration

SalesforceCustomKnowledgeArticleTypeConfigurationList: TypeAlias = list[
    "capo_kendra.types.salesforce_custom_knowledge_article_type_configuration.SalesforceCustomKnowledgeArticleTypeConfiguration"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: SalesforceCustomKnowledgeArticleTypeConfigurationList,
) -> list:
    import capo_kendra.types.salesforce_custom_knowledge_article_type_configuration

    out: list = []
    for item in value:
        out.append(
            capo_kendra.types.salesforce_custom_knowledge_article_type_configuration._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(
    data: list,
) -> SalesforceCustomKnowledgeArticleTypeConfigurationList:
    import capo_kendra.types.salesforce_custom_knowledge_article_type_configuration

    out: SalesforceCustomKnowledgeArticleTypeConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kendra.types.salesforce_custom_knowledge_article_type_configuration._deserialize_aws_json_1_1(
                item
            )
        )
    return out
