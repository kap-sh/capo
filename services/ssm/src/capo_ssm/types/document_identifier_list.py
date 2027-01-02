"""Generated from Smithy shape ``com.amazonaws.ssm#DocumentIdentifierList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.document_identifier

DocumentIdentifierList: TypeAlias = list[
    "capo_ssm.types.document_identifier.DocumentIdentifier"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DocumentIdentifierList:
    import capo_ssm.types.document_identifier

    out: DocumentIdentifierList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm.types.document_identifier._deserialize_aws_json_1_1(item))
    return out
