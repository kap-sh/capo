"""Generated from Smithy shape ``com.amazonaws.acm#RenewMemberCertificateOutput``."""

from typing_extensions import TypedDict


class RenewMemberCertificateOutput(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: RenewMemberCertificateOutput) -> dict:
    out: dict = {}
    return out


def deserialize_aws_json_1_1(data: dict) -> RenewMemberCertificateOutput:
    out: RenewMemberCertificateOutput = {}  # type: ignore[typeddict-item]
    return out
