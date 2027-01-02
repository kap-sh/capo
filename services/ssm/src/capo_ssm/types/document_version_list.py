"""Generated from Smithy shape ``com.amazonaws.ssm#DocumentVersionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.document_version_info

DocumentVersionList: TypeAlias = list[
    "capo_ssm.types.document_version_info.DocumentVersionInfo"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DocumentVersionList:
    import capo_ssm.types.document_version_info

    out: DocumentVersionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm.types.document_version_info._deserialize_aws_json_1_1(item))
    return out
