"""Generated from Smithy shape ``com.amazonaws.lakeformation#CreateLakeFormationIdentityCenterConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.catalog_id_string
    import capo_lakeformation.types.data_lake_principal_list
    import capo_lakeformation.types.external_filtering_configuration
    import capo_lakeformation.types.identity_center_instance_arn
    import capo_lakeformation.types.service_integration_list


class CreateLakeFormationIdentityCenterConfigurationRequest(TypedDict, closed=True):
    catalog_id: NotRequired[
        "capo_lakeformation.types.catalog_id_string.CatalogIdString"
    ]
    """<p>The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, view definitions, and other control information to manage your Lake Formation environment.</p>"""
    instance_arn: NotRequired[
        "capo_lakeformation.types.identity_center_instance_arn.IdentityCenterInstanceArn"
    ]
    """<p>The ARN of the IAM Identity Center instance for which the operation will be executed. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference.</p>"""
    external_filtering: NotRequired[
        "capo_lakeformation.types.external_filtering_configuration.ExternalFilteringConfiguration"
    ]
    """<p>A list of the account IDs of Amazon Web Services accounts of third-party applications that are allowed to access data managed by Lake Formation.</p>"""
    share_recipients: NotRequired[
        "capo_lakeformation.types.data_lake_principal_list.DataLakePrincipalList"
    ]
    """<p>A list of Amazon Web Services account IDs and/or Amazon Web Services organization/organizational unit ARNs that are allowed to access data managed by Lake Formation. </p> <p>If the <code>ShareRecipients</code> list includes valid values, a resource share is created with the principals you want to have access to the resources.</p> <p>If the <code>ShareRecipients</code> value is null or the list is empty, no resource share is created.</p>"""
    service_integrations: NotRequired[
        "capo_lakeformation.types.service_integration_list.ServiceIntegrationList"
    ]
    """<p>A list of service integrations for enabling trusted identity propagation with external services such as Redshift.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(
    value: CreateLakeFormationIdentityCenterConfigurationRequest,
) -> dict:
    out: dict = {}
    if "catalog_id" in value:
        out["CatalogId"] = value["catalog_id"]
    if "instance_arn" in value:
        out["InstanceArn"] = value["instance_arn"]
    if "external_filtering" in value:
        import capo_lakeformation.types.external_filtering_configuration

        out["ExternalFiltering"] = (
            capo_lakeformation.types.external_filtering_configuration._serialize_json(
                value["external_filtering"]
            )
        )
    if "share_recipients" in value:
        import capo_lakeformation.types.data_lake_principal_list

        out["ShareRecipients"] = (
            capo_lakeformation.types.data_lake_principal_list._serialize_json(
                value["share_recipients"]
            )
        )
    if "service_integrations" in value:
        import capo_lakeformation.types.service_integration_list

        out["ServiceIntegrations"] = (
            capo_lakeformation.types.service_integration_list._serialize_json(
                value["service_integrations"]
            )
        )
    return out
