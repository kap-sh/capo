"""Generated from Smithy shape ``com.amazonaws.transfer#CustomHttpHeaders``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_transfer.types.custom_http_header

CustomHttpHeaders: TypeAlias = list[
    "capo_transfer.types.custom_http_header.CustomHttpHeader"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CustomHttpHeaders) -> list:
    import capo_transfer.types.custom_http_header

    out: list = []
    for item in value:
        out.append(capo_transfer.types.custom_http_header._serialize_aws_json_1_1(item))
    return out


def _redact_sensitive(value: CustomHttpHeaders) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
