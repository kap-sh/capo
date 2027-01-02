"""Generated from Smithy shape ``com.amazonaws.securityagent#DiffSource``."""

from typing import TypeAlias

from typing_extensions import TypedDict

from capo_securityagent.errors import SerializationError
from capo_securityagent.types._unknown import UnknownUnionMember


class DiffSourceS3UriMember(TypedDict, closed=True):
    s3Uri: "str"


DiffSource: TypeAlias = DiffSourceS3UriMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: DiffSource) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"DiffSource: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "s3Uri" in value:
        return {"s3Uri": value["s3Uri"]}
    else:
        raise SerializationError("DiffSource: no variant present")
