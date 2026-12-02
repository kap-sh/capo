"""Generated from Smithy shape ``com.amazonaws.acm#RevokeMemberIssuedCertificateOutput``."""

from typing_extensions import TypedDict


class RevokeMemberIssuedCertificateOutput(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: RevokeMemberIssuedCertificateOutput) -> dict:
    out: dict = {}
    return out


def deserialize_aws_json_1_1(data: dict) -> RevokeMemberIssuedCertificateOutput:
    out: RevokeMemberIssuedCertificateOutput = {}  # type: ignore[typeddict-item]
    return out
