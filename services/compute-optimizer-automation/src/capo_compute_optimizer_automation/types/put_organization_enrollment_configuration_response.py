"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#PutOrganizationEnrollmentConfigurationResponse``."""

from typing_extensions import TypedDict


class PutOrganizationEnrollmentConfigurationResponse(TypedDict, closed=True):
    pass


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(
    value: PutOrganizationEnrollmentConfigurationResponse,
) -> dict:
    out: dict = {}
    return out


def deserialize_aws_json_1_0(
    data: dict,
) -> PutOrganizationEnrollmentConfigurationResponse:
    out: PutOrganizationEnrollmentConfigurationResponse = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: PutOrganizationEnrollmentConfigurationResponse) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> PutOrganizationEnrollmentConfigurationResponse:
    out: PutOrganizationEnrollmentConfigurationResponse = {}  # type: ignore[typeddict-item]
    return out
