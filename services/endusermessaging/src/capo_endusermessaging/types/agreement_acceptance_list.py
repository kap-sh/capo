"""Generated from Smithy shape ``com.amazonaws.endusermessaging#AgreementAcceptanceList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_endusermessaging.types.agreement_acceptance

AgreementAcceptanceList: TypeAlias = list[
    "capo_endusermessaging.types.agreement_acceptance.AgreementAcceptance"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AgreementAcceptanceList:
    import capo_endusermessaging.types.agreement_acceptance

    out: AgreementAcceptanceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_endusermessaging.types.agreement_acceptance._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: AgreementAcceptanceList) -> list[Any]:
    import capo_endusermessaging.types.agreement_acceptance

    return [
        capo_endusermessaging.types.agreement_acceptance._redact_sensitive(item)
        for item in value
    ]
