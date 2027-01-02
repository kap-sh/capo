"""Generated from Smithy shape ``com.amazonaws.acm#ValidationChallenge``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_acm.errors import DeserializationError
from capo_acm.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_acm.types.dns_validation_challenge
    import capo_acm.types.email_validation_challenge


class ValidationChallengeEmailValidationChallengeMember(TypedDict, closed=True):
    EmailValidationChallenge: (
        "capo_acm.types.email_validation_challenge.EmailValidationChallenge"
    )


class ValidationChallengeDnsValidationChallengeMember(TypedDict, closed=True):
    DnsValidationChallenge: (
        "capo_acm.types.dns_validation_challenge.DnsValidationChallenge"
    )


ValidationChallenge: TypeAlias = (
    ValidationChallengeEmailValidationChallengeMember
    | ValidationChallengeDnsValidationChallengeMember
    | UnknownUnionMember
)


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ValidationChallenge:
    if data.get("EmailValidationChallenge") is not None:
        import capo_acm.types.email_validation_challenge

        return {
            "EmailValidationChallenge": capo_acm.types.email_validation_challenge._deserialize_aws_json_1_1(
                data["EmailValidationChallenge"]
            )
        }
    elif data.get("DnsValidationChallenge") is not None:
        import capo_acm.types.dns_validation_challenge

        return {
            "DnsValidationChallenge": capo_acm.types.dns_validation_challenge._deserialize_aws_json_1_1(
                data["DnsValidationChallenge"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ValidationChallenge: no recognized variant key")
