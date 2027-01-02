"""Generated from Smithy shape ``com.amazonaws.invoicing#DocumentFormat``."""

from typing import Literal, TypeAlias, cast

"""<p>The standard format of an e-invoice document.</p>"""
DocumentFormat: TypeAlias = Literal[
    "UBL_2_1",
    "CXML_1_2",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DocumentFormat) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> DocumentFormat:
    return cast(DocumentFormat, data)
