"""Generated from Smithy shape ``com.amazonaws.assurance#AccountOutcomeList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.account_outcome

AccountOutcomeList: TypeAlias = list[
    "capo_assurance.types.account_outcome.AccountOutcome"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AccountOutcomeList) -> list:
    import capo_assurance.types.account_outcome

    out: list = []
    for item in value:
        out.append(capo_assurance.types.account_outcome.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> AccountOutcomeList:
    import capo_assurance.types.account_outcome

    out: AccountOutcomeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.account_outcome.deserialize_cbor(item))
    return out


def redact_sensitive(value: AccountOutcomeList) -> list[Any]:
    import capo_assurance.types.account_outcome

    return [
        capo_assurance.types.account_outcome.redact_sensitive(item) for item in value
    ]
