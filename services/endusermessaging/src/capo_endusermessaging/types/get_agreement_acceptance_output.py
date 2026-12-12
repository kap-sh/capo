"""Generated from Smithy shape ``com.amazonaws.endusermessaging#GetAgreementAcceptanceOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_endusermessaging.errors import DeserializationError

if TYPE_CHECKING:
    import capo_endusermessaging.types.agreement_acceptance


class GetAgreementAcceptanceOutput(TypedDict, closed=True):
    agreement_acceptance: (
        "capo_endusermessaging.types.agreement_acceptance.AgreementAcceptance"
    )
    """<p>The agreement acceptance.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetAgreementAcceptanceOutput) -> dict:
    out: dict = {}
    import capo_endusermessaging.types.agreement_acceptance

    out["agreementAcceptance"] = (
        capo_endusermessaging.types.agreement_acceptance.serialize_json(
            value["agreement_acceptance"]
        )
    )
    return out


def deserialize_json(data: dict) -> GetAgreementAcceptanceOutput:
    out: GetAgreementAcceptanceOutput = {}  # type: ignore[typeddict-item]
    if data.get("agreementAcceptance") is not None:
        import capo_endusermessaging.types.agreement_acceptance

        out["agreement_acceptance"] = (
            capo_endusermessaging.types.agreement_acceptance.deserialize_json(
                data["agreementAcceptance"]
            )
        )
    else:
        raise DeserializationError(
            "GetAgreementAcceptanceOutput.agreement_acceptance required"
        )
    return out


def redact_sensitive(value: GetAgreementAcceptanceOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "agreement_acceptance" in value:
        import capo_endusermessaging.types.agreement_acceptance

        out["agreement_acceptance"] = (
            capo_endusermessaging.types.agreement_acceptance.redact_sensitive(
                value["agreement_acceptance"]
            )
        )
    return out
