"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#ServiceSoftwareOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.boolean
    import capo_elasticsearch_service.types.deployment_close_date_time_stamp
    import capo_elasticsearch_service.types.deployment_status
    import capo_elasticsearch_service.types.string


class ServiceSoftwareOptions(TypedDict, closed=True):
    current_version: NotRequired["capo_elasticsearch_service.types.string.String"]
    """<p>The current service software version that is present on the domain.</p>"""
    new_version: NotRequired["capo_elasticsearch_service.types.string.String"]
    """<p>The new service software version if one is available.</p>"""
    update_available: NotRequired["capo_elasticsearch_service.types.boolean.Boolean"]
    """<p><code>True</code> if you are able to update you service software version. <code>False</code> if you are not able to update your service software version. </p>"""
    cancellable: NotRequired["capo_elasticsearch_service.types.boolean.Boolean"]
    """<p><code>True</code> if you are able to cancel your service software version update. <code>False</code> if you are not able to cancel your service software version. </p>"""
    update_status: NotRequired[
        "capo_elasticsearch_service.types.deployment_status.DeploymentStatus"
    ]
    """<p>The status of your service software update. This field can take the following values: <code>ELIGIBLE</code>, <code>PENDING_UPDATE</code>, <code>IN_PROGRESS</code>, <code>COMPLETED</code>, and <code>NOT_ELIGIBLE</code>.</p>"""
    description: NotRequired["capo_elasticsearch_service.types.string.String"]
    """<p>The description of the <code>UpdateStatus</code>.</p>"""
    automated_update_date: NotRequired[
        "capo_elasticsearch_service.types.deployment_close_date_time_stamp.DeploymentCloseDateTimeStamp"
    ]
    """<p>Timestamp, in Epoch time, until which you can manually request a service software update. After this date, we automatically update your service software.</p>"""
    optional_deployment: NotRequired["capo_elasticsearch_service.types.boolean.Boolean"]
    """<p><code>True</code> if a service software is never automatically updated. <code>False</code> if a service software is automatically updated after <code>AutomatedUpdateDate</code>. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServiceSoftwareOptions:
    out: ServiceSoftwareOptions = {}  # type: ignore[typeddict-item]
    if data.get("CurrentVersion") is not None:
        out["current_version"] = data["CurrentVersion"]
    if data.get("NewVersion") is not None:
        out["new_version"] = data["NewVersion"]
    if data.get("UpdateAvailable") is not None:
        out["update_available"] = data["UpdateAvailable"]
    if data.get("Cancellable") is not None:
        out["cancellable"] = data["Cancellable"]
    if data.get("UpdateStatus") is not None:
        import capo_elasticsearch_service.types.deployment_status

        out["update_status"] = (
            capo_elasticsearch_service.types.deployment_status._deserialize_json(
                data["UpdateStatus"]
            )
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("AutomatedUpdateDate") is not None:
        import capo_elasticsearch_service.types.deployment_close_date_time_stamp

        out["automated_update_date"] = (
            capo_elasticsearch_service.types.deployment_close_date_time_stamp._deserialize_json(
                data["AutomatedUpdateDate"]
            )
        )
    if data.get("OptionalDeployment") is not None:
        out["optional_deployment"] = data["OptionalDeployment"]
    return out
