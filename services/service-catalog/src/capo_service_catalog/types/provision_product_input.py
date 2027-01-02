"""Generated from Smithy shape ``com.amazonaws.servicecatalog#ProvisionProductInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog.types.accept_language
    import capo_service_catalog.types.id
    import capo_service_catalog.types.idempotency_token
    import capo_service_catalog.types.notification_arns
    import capo_service_catalog.types.portfolio_display_name
    import capo_service_catalog.types.product_view_name
    import capo_service_catalog.types.provisioned_product_name
    import capo_service_catalog.types.provisioning_artifact_name
    import capo_service_catalog.types.provisioning_parameters
    import capo_service_catalog.types.provisioning_preferences
    import capo_service_catalog.types.tags


class ProvisionProductInput(TypedDict, closed=True):
    accept_language: NotRequired[
        "capo_service_catalog.types.accept_language.AcceptLanguage"
    ]
    """<p>The language code.</p> <ul> <li> <p> <code>jp</code> - Japanese</p> </li> <li> <p> <code>zh</code> - Chinese</p> </li> </ul>"""
    product_id: NotRequired["capo_service_catalog.types.id.Id"]
    """<p>The product identifier. You must provide the name or ID, but not both.</p>"""
    product_name: NotRequired[
        "capo_service_catalog.types.product_view_name.ProductViewName"
    ]
    """<p>The name of the product. You must provide the name or ID, but not both.</p>"""
    provisioning_artifact_id: NotRequired["capo_service_catalog.types.id.Id"]
    """<p>The identifier of the provisioning artifact. You must provide the name or ID, but not both.</p>"""
    provisioning_artifact_name: NotRequired[
        "capo_service_catalog.types.provisioning_artifact_name.ProvisioningArtifactName"
    ]
    """<p>The name of the provisioning artifact. You must provide the name or ID, but not both.</p>"""
    path_id: NotRequired["capo_service_catalog.types.id.Id"]
    """<p>The path identifier of the product. This value is optional if the product has a default path, and required if the product has more than one path. To list the paths for a product, use <a>ListLaunchPaths</a>. You must provide the name or ID, but not both.</p>"""
    path_name: NotRequired[
        "capo_service_catalog.types.portfolio_display_name.PortfolioDisplayName"
    ]
    """<p>The name of the path. You must provide the name or ID, but not both.</p>"""
    provisioned_product_name: (
        "capo_service_catalog.types.provisioned_product_name.ProvisionedProductName"
    )
    """<p>A user-friendly name for the provisioned product. This value must be unique for the Amazon Web Services account and cannot be updated after the product is provisioned.</p>"""
    provisioning_parameters: NotRequired[
        "capo_service_catalog.types.provisioning_parameters.ProvisioningParameters"
    ]
    """<p>Parameters specified by the administrator that are required for provisioning the product.</p>"""
    provisioning_preferences: NotRequired[
        "capo_service_catalog.types.provisioning_preferences.ProvisioningPreferences"
    ]
    """<p>An object that contains information about the provisioning preferences for a stack set.</p>"""
    tags: NotRequired["capo_service_catalog.types.tags.Tags"]
    """<p>One or more tags.</p>"""
    notification_arns: NotRequired[
        "capo_service_catalog.types.notification_arns.NotificationArns"
    ]
    """<p>Passed to CloudFormation. The SNS topic ARNs to which to publish stack-related events.</p>"""
    provision_token: "capo_service_catalog.types.idempotency_token.IdempotencyToken"
    """<p>An idempotency token that uniquely identifies the provisioning request.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ProvisionProductInput) -> dict:
    out: dict = {}
    if "accept_language" in value:
        out["AcceptLanguage"] = value["accept_language"]
    if "product_id" in value:
        out["ProductId"] = value["product_id"]
    if "product_name" in value:
        out["ProductName"] = value["product_name"]
    if "provisioning_artifact_id" in value:
        out["ProvisioningArtifactId"] = value["provisioning_artifact_id"]
    if "provisioning_artifact_name" in value:
        out["ProvisioningArtifactName"] = value["provisioning_artifact_name"]
    if "path_id" in value:
        out["PathId"] = value["path_id"]
    if "path_name" in value:
        out["PathName"] = value["path_name"]
    out["ProvisionedProductName"] = value["provisioned_product_name"]
    if "provisioning_parameters" in value:
        import capo_service_catalog.types.provisioning_parameters

        out["ProvisioningParameters"] = (
            capo_service_catalog.types.provisioning_parameters._serialize_aws_json_1_1(
                value["provisioning_parameters"]
            )
        )
    if "provisioning_preferences" in value:
        import capo_service_catalog.types.provisioning_preferences

        out["ProvisioningPreferences"] = (
            capo_service_catalog.types.provisioning_preferences._serialize_aws_json_1_1(
                value["provisioning_preferences"]
            )
        )
    if "tags" in value:
        import capo_service_catalog.types.tags

        out["Tags"] = capo_service_catalog.types.tags._serialize_aws_json_1_1(
            value["tags"]
        )
    if "notification_arns" in value:
        import capo_service_catalog.types.notification_arns

        out["NotificationArns"] = (
            capo_service_catalog.types.notification_arns._serialize_aws_json_1_1(
                value["notification_arns"]
            )
        )
    out["ProvisionToken"] = value["provision_token"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ProvisionProductInput) -> dict:
    out: dict = {}
    if "accept_language" in value:
        out["AcceptLanguage"] = value["accept_language"]
    if "product_id" in value:
        out["ProductId"] = value["product_id"]
    if "product_name" in value:
        out["ProductName"] = value["product_name"]
    if "provisioning_artifact_id" in value:
        out["ProvisioningArtifactId"] = value["provisioning_artifact_id"]
    if "provisioning_artifact_name" in value:
        out["ProvisioningArtifactName"] = value["provisioning_artifact_name"]
    if "path_id" in value:
        out["PathId"] = value["path_id"]
    if "path_name" in value:
        out["PathName"] = value["path_name"]
    out["ProvisionedProductName"] = value["provisioned_product_name"]
    if "provisioning_parameters" in value:
        import capo_service_catalog.types.provisioning_parameters

        out["ProvisioningParameters"] = (
            capo_service_catalog.types.provisioning_parameters._serialize_cbor(
                value["provisioning_parameters"]
            )
        )
    if "provisioning_preferences" in value:
        import capo_service_catalog.types.provisioning_preferences

        out["ProvisioningPreferences"] = (
            capo_service_catalog.types.provisioning_preferences._serialize_cbor(
                value["provisioning_preferences"]
            )
        )
    if "tags" in value:
        import capo_service_catalog.types.tags

        out["Tags"] = capo_service_catalog.types.tags._serialize_cbor(value["tags"])
    if "notification_arns" in value:
        import capo_service_catalog.types.notification_arns

        out["NotificationArns"] = (
            capo_service_catalog.types.notification_arns._serialize_cbor(
                value["notification_arns"]
            )
        )
    out["ProvisionToken"] = value["provision_token"]
    return out
