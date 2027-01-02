"""Generated from Smithy shape ``com.amazonaws.servicecatalog#CreateProvisionedProductPlanOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog.types.id
    import capo_service_catalog.types.provisioned_product_name
    import capo_service_catalog.types.provisioned_product_plan_name


class CreateProvisionedProductPlanOutput(TypedDict, closed=True):
    plan_name: NotRequired[
        "capo_service_catalog.types.provisioned_product_plan_name.ProvisionedProductPlanName"
    ]
    """<p>The name of the plan.</p>"""
    plan_id: NotRequired["capo_service_catalog.types.id.Id"]
    """<p>The plan identifier.</p>"""
    provision_product_id: NotRequired["capo_service_catalog.types.id.Id"]
    """<p>The product identifier.</p>"""
    provisioned_product_name: NotRequired[
        "capo_service_catalog.types.provisioned_product_name.ProvisionedProductName"
    ]
    """<p>The user-friendly name of the provisioned product.</p>"""
    provisioning_artifact_id: NotRequired["capo_service_catalog.types.id.Id"]
    """<p>The identifier of the provisioning artifact.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateProvisionedProductPlanOutput:
    out: CreateProvisionedProductPlanOutput = {}  # type: ignore[typeddict-item]
    if data.get("PlanName") is not None:
        out["plan_name"] = data["PlanName"]
    if data.get("PlanId") is not None:
        out["plan_id"] = data["PlanId"]
    if data.get("ProvisionProductId") is not None:
        out["provision_product_id"] = data["ProvisionProductId"]
    if data.get("ProvisionedProductName") is not None:
        out["provisioned_product_name"] = data["ProvisionedProductName"]
    if data.get("ProvisioningArtifactId") is not None:
        out["provisioning_artifact_id"] = data["ProvisioningArtifactId"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> CreateProvisionedProductPlanOutput:
    out: CreateProvisionedProductPlanOutput = {}  # type: ignore[typeddict-item]
    if data.get("PlanName") is not None:
        out["plan_name"] = data["PlanName"]
    if data.get("PlanId") is not None:
        out["plan_id"] = data["PlanId"]
    if data.get("ProvisionProductId") is not None:
        out["provision_product_id"] = data["ProvisionProductId"]
    if data.get("ProvisionedProductName") is not None:
        out["provisioned_product_name"] = data["ProvisionedProductName"]
    if data.get("ProvisioningArtifactId") is not None:
        out["provisioning_artifact_id"] = data["ProvisioningArtifactId"]
    return out
