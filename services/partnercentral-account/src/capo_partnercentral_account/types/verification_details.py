"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#VerificationDetails``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_partnercentral_account.errors import SerializationError
from capo_partnercentral_account.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_partnercentral_account.types.business_verification_details
    import capo_partnercentral_account.types.registrant_verification_details


class VerificationDetailsBusinessVerificationDetailsMember(TypedDict, closed=True):
    BusinessVerificationDetails: "capo_partnercentral_account.types.business_verification_details.BusinessVerificationDetails"


class VerificationDetailsRegistrantVerificationDetailsMember(TypedDict, closed=True):
    RegistrantVerificationDetails: "capo_partnercentral_account.types.registrant_verification_details.RegistrantVerificationDetails"


VerificationDetails: TypeAlias = (
    VerificationDetailsBusinessVerificationDetailsMember
    | VerificationDetailsRegistrantVerificationDetailsMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: VerificationDetails) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"VerificationDetails: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "BusinessVerificationDetails" in value:
        import capo_partnercentral_account.types.business_verification_details

        return {
            "BusinessVerificationDetails": capo_partnercentral_account.types.business_verification_details._serialize_aws_json_1_0(
                value["BusinessVerificationDetails"]
            )
        }
    elif "RegistrantVerificationDetails" in value:
        import capo_partnercentral_account.types.registrant_verification_details

        return {
            "RegistrantVerificationDetails": capo_partnercentral_account.types.registrant_verification_details._serialize_aws_json_1_0(
                value["RegistrantVerificationDetails"]
            )
        }
    else:
        raise SerializationError("VerificationDetails: no variant present")


def _redact_sensitive(value: VerificationDetails) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "BusinessVerificationDetails" in value:
        import capo_partnercentral_account.types.business_verification_details

        out["BusinessVerificationDetails"] = (
            capo_partnercentral_account.types.business_verification_details._redact_sensitive(
                value["BusinessVerificationDetails"]
            )
        )
    return out
