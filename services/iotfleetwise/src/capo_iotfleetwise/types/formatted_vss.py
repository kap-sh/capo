"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#FormattedVss``."""

from typing import TypeAlias

from typing_extensions import TypedDict

from capo_iotfleetwise.errors import SerializationError
from capo_iotfleetwise.types._unknown import UnknownUnionMember


class FormattedVssVssJsonMember(TypedDict, closed=True):
    vssJson: "str"


FormattedVss: TypeAlias = FormattedVssVssJsonMember | UnknownUnionMember


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: FormattedVss) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"FormattedVss: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "vssJson" in value:
        return {"vssJson": value["vssJson"]}
    else:
        raise SerializationError("FormattedVss: no variant present")
