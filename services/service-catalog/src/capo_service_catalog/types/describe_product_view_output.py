"""Generated from Smithy shape ``com.amazonaws.servicecatalog#DescribeProductViewOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog.types.product_view_summary
    import capo_service_catalog.types.provisioning_artifacts


class DescribeProductViewOutput(TypedDict, closed=True):
    product_view_summary: NotRequired[
        "capo_service_catalog.types.product_view_summary.ProductViewSummary"
    ]
    """<p>Summary information about the product.</p>"""
    provisioning_artifacts: NotRequired[
        "capo_service_catalog.types.provisioning_artifacts.ProvisioningArtifacts"
    ]
    """<p>Information about the provisioning artifacts for the product.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeProductViewOutput:
    out: DescribeProductViewOutput = {}  # type: ignore[typeddict-item]
    if data.get("ProductViewSummary") is not None:
        import capo_service_catalog.types.product_view_summary

        out["product_view_summary"] = (
            capo_service_catalog.types.product_view_summary._deserialize_aws_json_1_1(
                data["ProductViewSummary"]
            )
        )
    if data.get("ProvisioningArtifacts") is not None:
        import capo_service_catalog.types.provisioning_artifacts

        out["provisioning_artifacts"] = (
            capo_service_catalog.types.provisioning_artifacts._deserialize_aws_json_1_1(
                data["ProvisioningArtifacts"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeProductViewOutput:
    out: DescribeProductViewOutput = {}  # type: ignore[typeddict-item]
    if data.get("ProductViewSummary") is not None:
        import capo_service_catalog.types.product_view_summary

        out["product_view_summary"] = (
            capo_service_catalog.types.product_view_summary._deserialize_cbor(
                data["ProductViewSummary"]
            )
        )
    if data.get("ProvisioningArtifacts") is not None:
        import capo_service_catalog.types.provisioning_artifacts

        out["provisioning_artifacts"] = (
            capo_service_catalog.types.provisioning_artifacts._deserialize_cbor(
                data["ProvisioningArtifacts"]
            )
        )
    return out
