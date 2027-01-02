"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeProjectOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.entity_description
    import capo_sagemaker.types.project_arn
    import capo_sagemaker.types.project_config_details
    import capo_sagemaker.types.project_entity_name
    import capo_sagemaker.types.project_id
    import capo_sagemaker.types.project_status
    import capo_sagemaker.types.project_type
    import capo_sagemaker.types.service_catalog_provisioned_product_details
    import capo_sagemaker.types.service_catalog_provisioning_details
    import capo_sagemaker.types.template_provider_detail_list
    import capo_sagemaker.types.timestamp
    import capo_sagemaker.types.user_context


class DescribeProjectOutput(TypedDict, closed=True):
    project_arn: NotRequired["capo_sagemaker.types.project_arn.ProjectArn"]
    """<p>The Amazon Resource Name (ARN) of the project.</p>"""
    project_name: NotRequired[
        "capo_sagemaker.types.project_entity_name.ProjectEntityName"
    ]
    """<p>The name of the project.</p>"""
    project_id: NotRequired["capo_sagemaker.types.project_id.ProjectId"]
    """<p>The ID of the project.</p>"""
    project_description: NotRequired[
        "capo_sagemaker.types.entity_description.EntityDescription"
    ]
    """<p>The description of the project.</p>"""
    service_catalog_provisioning_details: NotRequired[
        "capo_sagemaker.types.service_catalog_provisioning_details.ServiceCatalogProvisioningDetails"
    ]
    """<p>Information used to provision a service catalog product. For information, see <a href="https://docs.aws.amazon.com/servicecatalog/latest/adminguide/introduction.html">What is Amazon Web Services Service Catalog</a>.</p>"""
    service_catalog_provisioned_product_details: NotRequired[
        "capo_sagemaker.types.service_catalog_provisioned_product_details.ServiceCatalogProvisionedProductDetails"
    ]
    """<p>Information about a provisioned service catalog product.</p>"""
    project_status: NotRequired["capo_sagemaker.types.project_status.ProjectStatus"]
    """<p>The status of the project.</p>"""
    template_provider_details: NotRequired[
        "capo_sagemaker.types.template_provider_detail_list.TemplateProviderDetailList"
    ]
    """<p> An array of template providers associated with the project. </p>"""
    created_by: NotRequired["capo_sagemaker.types.user_context.UserContext"]
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time when the project was created.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The timestamp when project was last modified.</p>"""
    last_modified_by: NotRequired["capo_sagemaker.types.user_context.UserContext"]
    project_type: NotRequired["capo_sagemaker.types.project_type.ProjectType"]
    """<p>The type of the project. If this value is not returned, the project is a <code>CLASSIC</code> project.</p>"""
    project_config_details: NotRequired[
        "capo_sagemaker.types.project_config_details.ProjectConfigDetails"
    ]
    """<p>The configuration of a <code>STANDARD</code> project. Returned only for <code>STANDARD</code> projects.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeProjectOutput:
    out: DescribeProjectOutput = {}  # type: ignore[typeddict-item]
    if data.get("ProjectArn") is not None:
        out["project_arn"] = data["ProjectArn"]
    if data.get("ProjectName") is not None:
        out["project_name"] = data["ProjectName"]
    if data.get("ProjectId") is not None:
        out["project_id"] = data["ProjectId"]
    if data.get("ProjectDescription") is not None:
        out["project_description"] = data["ProjectDescription"]
    if data.get("ServiceCatalogProvisioningDetails") is not None:
        import capo_sagemaker.types.service_catalog_provisioning_details

        out["service_catalog_provisioning_details"] = (
            capo_sagemaker.types.service_catalog_provisioning_details._deserialize_aws_json_1_1(
                data["ServiceCatalogProvisioningDetails"]
            )
        )
    if data.get("ServiceCatalogProvisionedProductDetails") is not None:
        import capo_sagemaker.types.service_catalog_provisioned_product_details

        out["service_catalog_provisioned_product_details"] = (
            capo_sagemaker.types.service_catalog_provisioned_product_details._deserialize_aws_json_1_1(
                data["ServiceCatalogProvisionedProductDetails"]
            )
        )
    if data.get("ProjectStatus") is not None:
        import capo_sagemaker.types.project_status

        out["project_status"] = (
            capo_sagemaker.types.project_status._deserialize_aws_json_1_1(
                data["ProjectStatus"]
            )
        )
    if data.get("TemplateProviderDetails") is not None:
        import capo_sagemaker.types.template_provider_detail_list

        out["template_provider_details"] = (
            capo_sagemaker.types.template_provider_detail_list._deserialize_aws_json_1_1(
                data["TemplateProviderDetails"]
            )
        )
    if data.get("CreatedBy") is not None:
        import capo_sagemaker.types.user_context

        out["created_by"] = capo_sagemaker.types.user_context._deserialize_aws_json_1_1(
            data["CreatedBy"]
        )
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.timestamp

        out["last_modified_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("LastModifiedBy") is not None:
        import capo_sagemaker.types.user_context

        out["last_modified_by"] = (
            capo_sagemaker.types.user_context._deserialize_aws_json_1_1(
                data["LastModifiedBy"]
            )
        )
    if data.get("ProjectType") is not None:
        import capo_sagemaker.types.project_type

        out["project_type"] = (
            capo_sagemaker.types.project_type._deserialize_aws_json_1_1(
                data["ProjectType"]
            )
        )
    if data.get("ProjectConfigDetails") is not None:
        import capo_sagemaker.types.project_config_details

        out["project_config_details"] = (
            capo_sagemaker.types.project_config_details._deserialize_aws_json_1_1(
                data["ProjectConfigDetails"]
            )
        )
    return out
