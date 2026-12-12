"""Generated from Smithy shape ``com.amazonaws.endusermessaging#AgreementList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_endusermessaging.types.agreement

AgreementList: TypeAlias = list["capo_endusermessaging.types.agreement.Agreement"]


# --- restJson1 ser/de ---
def serialize_json(value: AgreementList) -> list:
    import capo_endusermessaging.types.agreement

    out: list = []
    for item in value:
        out.append(capo_endusermessaging.types.agreement.serialize_json(item))
    return out


def deserialize_json(data: list) -> AgreementList:
    import capo_endusermessaging.types.agreement

    out: AgreementList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_endusermessaging.types.agreement.deserialize_json(item))
    return out


def redact_sensitive(value: AgreementList) -> list[Any]:
    import capo_endusermessaging.types.agreement

    return [
        capo_endusermessaging.types.agreement.redact_sensitive(item) for item in value
    ]
