"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#DeleteOrganizationEnrollmentConfigurationResponse``."""

from typing_extensions import TypedDict


class DeleteOrganizationEnrollmentConfigurationResponse(TypedDict, closed=True):
    pass


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(
    value: DeleteOrganizationEnrollmentConfigurationResponse,
) -> dict:
    out: dict = {}
    return out


def deserialize_aws_json_1_0(
    data: dict,
) -> DeleteOrganizationEnrollmentConfigurationResponse:
    out: DeleteOrganizationEnrollmentConfigurationResponse = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteOrganizationEnrollmentConfigurationResponse) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> DeleteOrganizationEnrollmentConfigurationResponse:
    out: DeleteOrganizationEnrollmentConfigurationResponse = {}  # type: ignore[typeddict-item]
    return out
