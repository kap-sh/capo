"""Generated from Smithy shape ``com.amazonaws.ssmsap#Application``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_ssm_sap.types.app_registry_arn
    import capo_ssm_sap.types.application_arn_list
    import capo_ssm_sap.types.application_discovery_status
    import capo_ssm_sap.types.application_id
    import capo_ssm_sap.types.application_status
    import capo_ssm_sap.types.application_type
    import capo_ssm_sap.types.component_id_list
    import capo_ssm_sap.types.ssm_sap_arn


class Application(TypedDict, closed=True):
    id: NotRequired["capo_ssm_sap.types.application_id.ApplicationId"]
    """<p>The ID of the application.</p>"""
    type: NotRequired["capo_ssm_sap.types.application_type.ApplicationType"]
    """<p>The type of the application.</p>"""
    arn: NotRequired["capo_ssm_sap.types.ssm_sap_arn.SsmSapArn"]
    """<p>The Amazon Resource Name (ARN) of the application.</p>"""
    app_registry_arn: NotRequired["capo_ssm_sap.types.app_registry_arn.AppRegistryArn"]
    """<p>The Amazon Resource Name (ARN) of the AWS Service Catalog AppRegistry application. This member is deprecated. Use Id or Arn instead.</p>"""
    status: NotRequired["capo_ssm_sap.types.application_status.ApplicationStatus"]
    """<p>The status of the application.</p>"""
    discovery_status: NotRequired[
        "capo_ssm_sap.types.application_discovery_status.ApplicationDiscoveryStatus"
    ]
    """<p>The latest discovery result for the application.</p>"""
    components: NotRequired["capo_ssm_sap.types.component_id_list.ComponentIdList"]
    """<p>The components of the application.</p>"""
    last_updated: NotRequired["datetime.datetime"]
    """<p>The time at which the application was last updated.</p>"""
    status_message: NotRequired["str"]
    """<p>The status message.</p>"""
    associated_application_arns: NotRequired[
        "capo_ssm_sap.types.application_arn_list.ApplicationArnList"
    ]
    """<p>The Amazon Resource Names of the associated AWS Systems Manager for SAP applications.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Application:
    out: Application = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Type") is not None:
        import capo_ssm_sap.types.application_type

        out["type"] = capo_ssm_sap.types.application_type._deserialize_json(
            data["Type"]
        )
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("AppRegistryArn") is not None:
        out["app_registry_arn"] = data["AppRegistryArn"]
    if data.get("Status") is not None:
        import capo_ssm_sap.types.application_status

        out["status"] = capo_ssm_sap.types.application_status._deserialize_json(
            data["Status"]
        )
    if data.get("DiscoveryStatus") is not None:
        import capo_ssm_sap.types.application_discovery_status

        out["discovery_status"] = (
            capo_ssm_sap.types.application_discovery_status._deserialize_json(
                data["DiscoveryStatus"]
            )
        )
    if data.get("Components") is not None:
        import capo_ssm_sap.types.component_id_list

        out["components"] = capo_ssm_sap.types.component_id_list._deserialize_json(
            data["Components"]
        )
    if data.get("LastUpdated") is not None:
        import capo_ssm_sap.types._prelude.timestamp

        out["last_updated"] = capo_ssm_sap.types._prelude.timestamp._deserialize_json(
            data["LastUpdated"]
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    if data.get("AssociatedApplicationArns") is not None:
        import capo_ssm_sap.types.application_arn_list

        out["associated_application_arns"] = (
            capo_ssm_sap.types.application_arn_list._deserialize_json(
                data["AssociatedApplicationArns"]
            )
        )
    return out
