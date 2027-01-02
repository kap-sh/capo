"""Generated from Smithy shape ``com.amazonaws.ssm#DocumentParameterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.document_parameter

DocumentParameterList: TypeAlias = list[
    "capo_ssm.types.document_parameter.DocumentParameter"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DocumentParameterList:
    import capo_ssm.types.document_parameter

    out: DocumentParameterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm.types.document_parameter._deserialize_aws_json_1_1(item))
    return out
