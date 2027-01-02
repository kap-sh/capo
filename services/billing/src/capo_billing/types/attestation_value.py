"""Generated from Smithy shape ``com.amazonaws.billing#AttestationValue``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_billing.errors import SerializationError
from capo_billing.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_billing.types.amount
    import capo_billing.types.attestation_quantities


class AttestationValueAttestationAmountMember(TypedDict, closed=True):
    attestationAmount: "capo_billing.types.amount.Amount"


class AttestationValueAttestationQuantitiesMember(TypedDict, closed=True):
    attestationQuantities: (
        "capo_billing.types.attestation_quantities.AttestationQuantities"
    )


AttestationValue: TypeAlias = (
    AttestationValueAttestationAmountMember
    | AttestationValueAttestationQuantitiesMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AttestationValue) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"AttestationValue: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "attestationAmount" in value:
        import capo_billing.types.amount

        return {
            "attestationAmount": capo_billing.types.amount._serialize_aws_json_1_0(
                value["attestationAmount"]
            )
        }
    elif "attestationQuantities" in value:
        import capo_billing.types.attestation_quantities

        return {
            "attestationQuantities": capo_billing.types.attestation_quantities._serialize_aws_json_1_0(
                value["attestationQuantities"]
            )
        }
    else:
        raise SerializationError("AttestationValue: no variant present")
