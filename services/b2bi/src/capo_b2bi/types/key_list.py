"""Generated from Smithy shape ``com.amazonaws.b2bi#KeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_b2bi.types.sample_document_keys

KeyList: TypeAlias = list["capo_b2bi.types.sample_document_keys.SampleDocumentKeys"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: KeyList) -> list:
    import capo_b2bi.types.sample_document_keys

    out: list = []
    for item in value:
        out.append(capo_b2bi.types.sample_document_keys._serialize_aws_json_1_0(item))
    return out


def _deserialize_aws_json_1_0(data: list) -> KeyList:
    import capo_b2bi.types.sample_document_keys

    out: KeyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_b2bi.types.sample_document_keys._deserialize_aws_json_1_0(item))
    return out
