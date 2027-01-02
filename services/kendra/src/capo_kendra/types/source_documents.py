"""Generated from Smithy shape ``com.amazonaws.kendra#SourceDocuments``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.source_document

SourceDocuments: TypeAlias = list["capo_kendra.types.source_document.SourceDocument"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SourceDocuments:
    import capo_kendra.types.source_document

    out: SourceDocuments = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kendra.types.source_document._deserialize_aws_json_1_1(item))
    return out
