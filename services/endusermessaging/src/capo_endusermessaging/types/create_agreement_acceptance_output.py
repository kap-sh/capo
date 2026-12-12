"""Generated from Smithy shape ``com.amazonaws.endusermessaging#CreateAgreementAcceptanceOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_endusermessaging.errors import DeserializationError

if TYPE_CHECKING:
    import capo_endusermessaging.types.agreement_acceptance


class CreateAgreementAcceptanceOutput(TypedDict, closed=True):
    agreement_acceptance: (
        "capo_endusermessaging.types.agreement_acceptance.AgreementAcceptance"
    )
    """<p>The agreement acceptance that you created. The acceptance includes the agreement, so you can see the terms that you accepted.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateAgreementAcceptanceOutput) -> dict:
    out: dict = {}
    import capo_endusermessaging.types.agreement_acceptance

    out["agreementAcceptance"] = (
        capo_endusermessaging.types.agreement_acceptance.serialize_json(
            value["agreement_acceptance"]
        )
    )
    return out


def deserialize_json(data: dict) -> CreateAgreementAcceptanceOutput:
    out: CreateAgreementAcceptanceOutput = {}  # type: ignore[typeddict-item]
    if data.get("agreementAcceptance") is not None:
        import capo_endusermessaging.types.agreement_acceptance

        out["agreement_acceptance"] = (
            capo_endusermessaging.types.agreement_acceptance.deserialize_json(
                data["agreementAcceptance"]
            )
        )
    else:
        raise DeserializationError(
            "CreateAgreementAcceptanceOutput.agreement_acceptance required"
        )
    return out


def redact_sensitive(value: CreateAgreementAcceptanceOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "agreement_acceptance" in value:
        import capo_endusermessaging.types.agreement_acceptance

        out["agreement_acceptance"] = (
            capo_endusermessaging.types.agreement_acceptance.redact_sensitive(
                value["agreement_acceptance"]
            )
        )
    return out
