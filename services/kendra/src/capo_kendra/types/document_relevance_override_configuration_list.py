"""Generated from Smithy shape ``com.amazonaws.kendra#DocumentRelevanceOverrideConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.document_relevance_configuration

DocumentRelevanceOverrideConfigurationList: TypeAlias = list[
    "capo_kendra.types.document_relevance_configuration.DocumentRelevanceConfiguration"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DocumentRelevanceOverrideConfigurationList) -> list:
    import capo_kendra.types.document_relevance_configuration

    out: list = []
    for item in value:
        out.append(
            capo_kendra.types.document_relevance_configuration._serialize_aws_json_1_1(
                item
            )
        )
    return out
