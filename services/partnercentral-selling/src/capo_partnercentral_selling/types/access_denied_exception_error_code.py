"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#AccessDeniedExceptionErrorCode``."""

from typing import Literal, TypeAlias, cast

"""<p>The code that identifies why AWS Partner Central denied access to the requested operation.</p>"""
AccessDeniedExceptionErrorCode: TypeAlias = Literal[
    "INCOMPATIBLE_BENEFIT_AWS_PARTNER_STATE",
    "SEARCH_OPPORTUNITIES_NOT_ENABLED",
    "SEARCH_OPPORTUNITIES_DATA_NOT_ROUTED_TO_DDB",
    "OPPORTUNITY_BULK_JOB_NOT_ENABLED",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: AccessDeniedExceptionErrorCode) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> AccessDeniedExceptionErrorCode:
    return cast(AccessDeniedExceptionErrorCode, data)
