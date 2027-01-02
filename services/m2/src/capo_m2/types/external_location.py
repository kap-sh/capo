"""Generated from Smithy shape ``com.amazonaws.m2#ExternalLocation``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_m2.errors import SerializationError
from capo_m2.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_m2.types.string2000


class ExternalLocationS3LocationMember(TypedDict, closed=True):
    s3Location: "capo_m2.types.string2000.String2000"


ExternalLocation: TypeAlias = ExternalLocationS3LocationMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: ExternalLocation) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ExternalLocation: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "s3Location" in value:
        return {"s3Location": value["s3Location"]}
    else:
        raise SerializationError("ExternalLocation: no variant present")
