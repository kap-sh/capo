"""Generated from Smithy shape ``com.amazonaws.ssm#AttachmentsSourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.attachments_source

AttachmentsSourceList: TypeAlias = list[
    "capo_ssm.types.attachments_source.AttachmentsSource"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AttachmentsSourceList) -> list:
    import capo_ssm.types.attachments_source

    out: list = []
    for item in value:
        out.append(capo_ssm.types.attachments_source._serialize_aws_json_1_1(item))
    return out
