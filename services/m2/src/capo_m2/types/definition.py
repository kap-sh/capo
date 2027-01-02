"""Generated from Smithy shape ``com.amazonaws.m2#Definition``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_m2.errors import SerializationError
from capo_m2.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_m2.types.string2000
    import capo_m2.types.string_free65000


class DefinitionS3LocationMember(TypedDict, closed=True):
    s3Location: "capo_m2.types.string2000.String2000"


class DefinitionContentMember(TypedDict, closed=True):
    content: "capo_m2.types.string_free65000.StringFree65000"


Definition: TypeAlias = (
    DefinitionS3LocationMember | DefinitionContentMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: Definition) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"Definition: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "s3Location" in value:
        return {"s3Location": value["s3Location"]}
    elif "content" in value:
        return {"content": value["content"]}
    else:
        raise SerializationError("Definition: no variant present")
