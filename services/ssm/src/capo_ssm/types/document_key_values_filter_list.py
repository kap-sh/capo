"""Generated from Smithy shape ``com.amazonaws.ssm#DocumentKeyValuesFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.document_key_values_filter

DocumentKeyValuesFilterList: TypeAlias = list[
    "capo_ssm.types.document_key_values_filter.DocumentKeyValuesFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DocumentKeyValuesFilterList) -> list:
    import capo_ssm.types.document_key_values_filter

    out: list = []
    for item in value:
        out.append(
            capo_ssm.types.document_key_values_filter._serialize_aws_json_1_1(item)
        )
    return out
