"""Generated from Smithy shape ``com.amazonaws.connecthealth#S3Sources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connecthealth.types.s3_source

S3Sources: TypeAlias = list["capo_connecthealth.types.s3_source.S3Source"]


# --- restJson1 ser/de ---
def _serialize_json(value: S3Sources) -> list:
    import capo_connecthealth.types.s3_source

    out: list = []
    for item in value:
        out.append(capo_connecthealth.types.s3_source._serialize_json(item))
    return out


def _deserialize_json(data: list) -> S3Sources:
    import capo_connecthealth.types.s3_source

    out: S3Sources = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connecthealth.types.s3_source._deserialize_json(item))
    return out
