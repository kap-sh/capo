"""Generated from Smithy shape ``com.amazonaws.kendra#DocumentMetadataConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.document_metadata_configuration

DocumentMetadataConfigurationList: TypeAlias = list[
    "capo_kendra.types.document_metadata_configuration.DocumentMetadataConfiguration"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DocumentMetadataConfigurationList) -> list:
    import capo_kendra.types.document_metadata_configuration

    out: list = []
    for item in value:
        out.append(
            capo_kendra.types.document_metadata_configuration._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> DocumentMetadataConfigurationList:
    import capo_kendra.types.document_metadata_configuration

    out: DocumentMetadataConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kendra.types.document_metadata_configuration._deserialize_aws_json_1_1(
                item
            )
        )
    return out
