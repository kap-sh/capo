"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#DeleteOrganizationEnrollmentConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer_automation.types.client_token
    import capo_compute_optimizer_automation.types.organization_enrollment_configuration_types
    import capo_compute_optimizer_automation.types.organization_target


class DeleteOrganizationEnrollmentConfigurationRequest(TypedDict, closed=True):
    target: (
        "capo_compute_optimizer_automation.types.organization_target.OrganizationTarget"
    )
    """<p> The account, organizational unit (OU), or organization root whose organization enrollment configuration you want to delete. </p>"""
    configuration_types: "capo_compute_optimizer_automation.types.organization_enrollment_configuration_types.OrganizationEnrollmentConfigurationTypes"
    """<p> The organization enrollment configuration types to delete from the target. </p>"""
    client_token: NotRequired[
        "capo_compute_optimizer_automation.types.client_token.ClientToken"
    ]
    """<p> A unique identifier to ensure idempotency of the request. </p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(
    value: DeleteOrganizationEnrollmentConfigurationRequest,
) -> dict:
    out: dict = {}
    import capo_compute_optimizer_automation.types.organization_target

    out["target"] = (
        capo_compute_optimizer_automation.types.organization_target.serialize_aws_json_1_0(
            value["target"]
        )
    )
    import capo_compute_optimizer_automation.types.organization_enrollment_configuration_types

    out["configurationTypes"] = (
        capo_compute_optimizer_automation.types.organization_enrollment_configuration_types.serialize_aws_json_1_0(
            value["configuration_types"]
        )
    )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


def deserialize_aws_json_1_0(
    data: dict,
) -> DeleteOrganizationEnrollmentConfigurationRequest:
    out: DeleteOrganizationEnrollmentConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("target") is not None:
        import capo_compute_optimizer_automation.types.organization_target

        out["target"] = (
            capo_compute_optimizer_automation.types.organization_target.deserialize_aws_json_1_0(
                data["target"]
            )
        )
    else:
        out["target"] = {"$unknown": {"name": ""}}
    if data.get("configurationTypes") is not None:
        import capo_compute_optimizer_automation.types.organization_enrollment_configuration_types

        out["configuration_types"] = (
            capo_compute_optimizer_automation.types.organization_enrollment_configuration_types.deserialize_aws_json_1_0(
                data["configurationTypes"]
            )
        )
    else:
        out["configuration_types"] = []
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteOrganizationEnrollmentConfigurationRequest) -> dict:
    out: dict = {}
    import capo_compute_optimizer_automation.types.organization_target

    out["target"] = (
        capo_compute_optimizer_automation.types.organization_target.serialize_cbor(
            value["target"]
        )
    )
    import capo_compute_optimizer_automation.types.organization_enrollment_configuration_types

    out["configurationTypes"] = (
        capo_compute_optimizer_automation.types.organization_enrollment_configuration_types.serialize_cbor(
            value["configuration_types"]
        )
    )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


def deserialize_cbor(data: dict) -> DeleteOrganizationEnrollmentConfigurationRequest:
    out: DeleteOrganizationEnrollmentConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("target") is not None:
        import capo_compute_optimizer_automation.types.organization_target

        out["target"] = (
            capo_compute_optimizer_automation.types.organization_target.deserialize_cbor(
                data["target"]
            )
        )
    else:
        out["target"] = {"$unknown": {"name": ""}}
    if data.get("configurationTypes") is not None:
        import capo_compute_optimizer_automation.types.organization_enrollment_configuration_types

        out["configuration_types"] = (
            capo_compute_optimizer_automation.types.organization_enrollment_configuration_types.deserialize_cbor(
                data["configurationTypes"]
            )
        )
    else:
        out["configuration_types"] = []
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out
