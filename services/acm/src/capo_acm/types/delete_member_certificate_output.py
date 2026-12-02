"""Generated from Smithy shape ``com.amazonaws.acm#DeleteMemberCertificateOutput``."""

from typing_extensions import TypedDict


class DeleteMemberCertificateOutput(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DeleteMemberCertificateOutput) -> dict:
    out: dict = {}
    return out


def deserialize_aws_json_1_1(data: dict) -> DeleteMemberCertificateOutput:
    out: DeleteMemberCertificateOutput = {}  # type: ignore[typeddict-item]
    return out
