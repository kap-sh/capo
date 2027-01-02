"""Generated from Smithy shape ``com.amazonaws.novaact#CallResultContent``."""

from typing import TypeAlias

from typing_extensions import TypedDict

from capo_nova_act.errors import SerializationError
from capo_nova_act.types._unknown import UnknownUnionMember


class CallResultContentTextMember(TypedDict, closed=True):
    text: "str"


CallResultContent: TypeAlias = CallResultContentTextMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: CallResultContent) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"CallResultContent: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "text" in value:
        return {"text": value["text"]}
    else:
        raise SerializationError("CallResultContent: no variant present")
