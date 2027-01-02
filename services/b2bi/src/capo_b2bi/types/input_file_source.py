"""Generated from Smithy shape ``com.amazonaws.b2bi#InputFileSource``."""

from typing import TypeAlias

from typing_extensions import TypedDict

from capo_b2bi.errors import SerializationError
from capo_b2bi.types._unknown import UnknownUnionMember


class InputFileSourceFileContentMember(TypedDict, closed=True):
    fileContent: "str"


InputFileSource: TypeAlias = InputFileSourceFileContentMember | UnknownUnionMember


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: InputFileSource) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"InputFileSource: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "fileContent" in value:
        return {"fileContent": value["fileContent"]}
    else:
        raise SerializationError("InputFileSource: no variant present")
