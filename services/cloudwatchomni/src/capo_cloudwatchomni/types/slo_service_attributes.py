"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SloServiceAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.slo_service_attribute_value


class SloServiceAttributes(TypedDict, closed=True):
    service_name: (
        "capo_cloudwatchomni.types.slo_service_attribute_value.SloServiceAttributeValue"
    )
    """The name of the service, the OpenTelemetry service.name attribute."""
    service_namespace: NotRequired[
        "capo_cloudwatchomni.types.slo_service_attribute_value.SloServiceAttributeValue"
    ]
    """The namespace of the service, the OpenTelemetry service.namespace attribute."""
    cloud_provider: NotRequired[
        "capo_cloudwatchomni.types.slo_service_attribute_value.SloServiceAttributeValue"
    ]
    """The cloud provider the service runs on, the OpenTelemetry cloud.provider attribute, such as aws."""
    cloud_account_id: NotRequired[
        "capo_cloudwatchomni.types.slo_service_attribute_value.SloServiceAttributeValue"
    ]
    """The cloud account the service runs in, the OpenTelemetry cloud.account.id attribute."""
    cloud_region: NotRequired[
        "capo_cloudwatchomni.types.slo_service_attribute_value.SloServiceAttributeValue"
    ]
    """The cloud region the service runs in, the OpenTelemetry cloud.region attribute, such as us-east-1."""
    deployment_environment_name: NotRequired[
        "capo_cloudwatchomni.types.slo_service_attribute_value.SloServiceAttributeValue"
    ]
    """The deployment environment of the service, the OpenTelemetry deployment.environment.name attribute, such as prod."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SloServiceAttributes) -> dict:
    out: dict = {}
    out["serviceName"] = value["service_name"]
    if "service_namespace" in value:
        out["serviceNamespace"] = value["service_namespace"]
    if "cloud_provider" in value:
        out["cloudProvider"] = value["cloud_provider"]
    if "cloud_account_id" in value:
        out["cloudAccountId"] = value["cloud_account_id"]
    if "cloud_region" in value:
        out["cloudRegion"] = value["cloud_region"]
    if "deployment_environment_name" in value:
        out["deploymentEnvironmentName"] = value["deployment_environment_name"]
    return out


def _deserialize_cbor(data: dict) -> SloServiceAttributes:
    out: SloServiceAttributes = {}  # type: ignore[typeddict-item]
    if data.get("serviceName") is not None:
        out["service_name"] = data["serviceName"]
    else:
        out["service_name"] = ""
    if data.get("serviceNamespace") is not None:
        out["service_namespace"] = data["serviceNamespace"]
    if data.get("cloudProvider") is not None:
        out["cloud_provider"] = data["cloudProvider"]
    if data.get("cloudAccountId") is not None:
        out["cloud_account_id"] = data["cloudAccountId"]
    if data.get("cloudRegion") is not None:
        out["cloud_region"] = data["cloudRegion"]
    if data.get("deploymentEnvironmentName") is not None:
        out["deployment_environment_name"] = data["deploymentEnvironmentName"]
    return out
