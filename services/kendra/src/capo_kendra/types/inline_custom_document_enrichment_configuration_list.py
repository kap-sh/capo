"""Generated from Smithy shape ``com.amazonaws.kendra#InlineCustomDocumentEnrichmentConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.inline_custom_document_enrichment_configuration

InlineCustomDocumentEnrichmentConfigurationList: TypeAlias = list[
    "capo_kendra.types.inline_custom_document_enrichment_configuration.InlineCustomDocumentEnrichmentConfiguration"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: InlineCustomDocumentEnrichmentConfigurationList,
) -> list:
    import capo_kendra.types.inline_custom_document_enrichment_configuration

    out: list = []
    for item in value:
        out.append(
            capo_kendra.types.inline_custom_document_enrichment_configuration._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(
    data: list,
) -> InlineCustomDocumentEnrichmentConfigurationList:
    import capo_kendra.types.inline_custom_document_enrichment_configuration

    out: InlineCustomDocumentEnrichmentConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kendra.types.inline_custom_document_enrichment_configuration._deserialize_aws_json_1_1(
                item
            )
        )
    return out
