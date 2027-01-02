"""Generated from Smithy shape ``com.amazonaws.devopsagent#RegisteredService``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_devops_agent.types.additional_service_details
    import capo_devops_agent.types.document_list
    import capo_devops_agent.types.kms_key_arn
    import capo_devops_agent.types.private_connection_name
    import capo_devops_agent.types.service
    import capo_devops_agent.types.service_id
    import capo_devops_agent.types.service_name


class RegisteredService(TypedDict, closed=True):
    service_id: "capo_devops_agent.types.service_id.ServiceId"
    """<p>The unique identifier of a service.</p>"""
    service_type: "capo_devops_agent.types.service.Service"
    """<p>The service type e.g github or dynatrace</p>"""
    name: NotRequired["capo_devops_agent.types.service_name.ServiceName"]
    """<p>The display name of the registered service.</p>"""
    accessible_resources: NotRequired[
        "capo_devops_agent.types.document_list.DocumentList"
    ]
    """<p>List of accessible resources for this service.</p>"""
    additional_service_details: NotRequired[
        "capo_devops_agent.types.additional_service_details.AdditionalServiceDetails"
    ]
    """<p>Additional details specific to the service type.</p>"""
    kms_key_arn: NotRequired["capo_devops_agent.types.kms_key_arn.KmsKeyArn"]
    """<p>The ARN of the AWS Key Management Service (AWS KMS) customer managed key that's used to encrypt resources.</p>"""
    private_connection_name: NotRequired[
        "capo_devops_agent.types.private_connection_name.PrivateConnectionName"
    ]
    """<p>The name of the private connection used for VPC connectivity.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the service was registered.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the service was last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RegisteredService:
    out: RegisteredService = {}  # type: ignore[typeddict-item]
    if data.get("serviceId") is not None:
        out["service_id"] = data["serviceId"]
    else:
        out["service_id"] = ""
    if data.get("serviceType") is not None:
        import capo_devops_agent.types.service

        out["service_type"] = capo_devops_agent.types.service._deserialize_json(
            data["serviceType"]
        )
    else:
        import typing

        out["service_type"] = typing.cast("capo_devops_agent.types.service.Service", "")
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("accessibleResources") is not None:
        import capo_devops_agent.types.document_list

        out["accessible_resources"] = (
            capo_devops_agent.types.document_list._deserialize_json(
                data["accessibleResources"]
            )
        )
    if data.get("additionalServiceDetails") is not None:
        import capo_devops_agent.types.additional_service_details

        out["additional_service_details"] = (
            capo_devops_agent.types.additional_service_details._deserialize_json(
                data["additionalServiceDetails"]
            )
        )
    if data.get("kmsKeyArn") is not None:
        out["kms_key_arn"] = data["kmsKeyArn"]
    if data.get("privateConnectionName") is not None:
        out["private_connection_name"] = data["privateConnectionName"]
    if data.get("createdAt") is not None:
        import datetime

        out["created_at"] = datetime.datetime.fromisoformat(
            data["createdAt"].replace("Z", "+00:00")
        )
    if data.get("updatedAt") is not None:
        import datetime

        out["updated_at"] = datetime.datetime.fromisoformat(
            data["updatedAt"].replace("Z", "+00:00")
        )
    return out


def _redact_sensitive(value: RegisteredService) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "additional_service_details" in value:
        import capo_devops_agent.types.additional_service_details

        out["additional_service_details"] = (
            capo_devops_agent.types.additional_service_details._redact_sensitive(
                value["additional_service_details"]
            )
        )
    return out
