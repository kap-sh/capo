"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#VerificationResponseDetails``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_partnercentral_account.errors import DeserializationError
from capo_partnercentral_account.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_partnercentral_account.types.business_verification_response
    import capo_partnercentral_account.types.registrant_verification_response


class VerificationResponseDetailsBusinessVerificationResponseMember(
    TypedDict, closed=True
):
    BusinessVerificationResponse: "capo_partnercentral_account.types.business_verification_response.BusinessVerificationResponse"


class VerificationResponseDetailsRegistrantVerificationResponseMember(
    TypedDict, closed=True
):
    RegistrantVerificationResponse: "capo_partnercentral_account.types.registrant_verification_response.RegistrantVerificationResponse"


VerificationResponseDetails: TypeAlias = (
    VerificationResponseDetailsBusinessVerificationResponseMember
    | VerificationResponseDetailsRegistrantVerificationResponseMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> VerificationResponseDetails:
    if data.get("BusinessVerificationResponse") is not None:
        import capo_partnercentral_account.types.business_verification_response

        return {
            "BusinessVerificationResponse": capo_partnercentral_account.types.business_verification_response._deserialize_aws_json_1_0(
                data["BusinessVerificationResponse"]
            )
        }
    elif data.get("RegistrantVerificationResponse") is not None:
        import capo_partnercentral_account.types.registrant_verification_response

        return {
            "RegistrantVerificationResponse": capo_partnercentral_account.types.registrant_verification_response._deserialize_aws_json_1_0(
                data["RegistrantVerificationResponse"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "VerificationResponseDetails: no recognized variant key"
        )


def _redact_sensitive(value: VerificationResponseDetails) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "BusinessVerificationResponse" in value:
        import capo_partnercentral_account.types.business_verification_response

        out["BusinessVerificationResponse"] = (
            capo_partnercentral_account.types.business_verification_response._redact_sensitive(
                value["BusinessVerificationResponse"]
            )
        )
    return out
