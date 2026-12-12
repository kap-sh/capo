"""Generated from Smithy shape ``com.amazonaws.endusermessaging#AgreementAcceptanceList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_endusermessaging.types.agreement_acceptance

AgreementAcceptanceList: TypeAlias = list[
    "capo_endusermessaging.types.agreement_acceptance.AgreementAcceptance"
]


# --- restJson1 ser/de ---
def serialize_json(value: AgreementAcceptanceList) -> list:
    import capo_endusermessaging.types.agreement_acceptance

    out: list = []
    for item in value:
        out.append(
            capo_endusermessaging.types.agreement_acceptance.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> AgreementAcceptanceList:
    import capo_endusermessaging.types.agreement_acceptance

    out: AgreementAcceptanceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_endusermessaging.types.agreement_acceptance.deserialize_json(item)
        )
    return out


def redact_sensitive(value: AgreementAcceptanceList) -> list[Any]:
    import capo_endusermessaging.types.agreement_acceptance

    return [
        capo_endusermessaging.types.agreement_acceptance.redact_sensitive(item)
        for item in value
    ]
