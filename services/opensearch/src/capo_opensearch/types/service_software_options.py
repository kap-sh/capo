"""Generated from Smithy shape ``com.amazonaws.opensearch#ServiceSoftwareOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.boolean
    import capo_opensearch.types.deployment_close_date_time_stamp
    import capo_opensearch.types.deployment_status
    import capo_opensearch.types.string


class ServiceSoftwareOptions(TypedDict, closed=True):
    current_version: NotRequired["capo_opensearch.types.string.String"]
    """<p>The current service software version present on the domain.</p>"""
    new_version: NotRequired["capo_opensearch.types.string.String"]
    """<p>The new service software version, if one is available.</p>"""
    update_available: NotRequired["capo_opensearch.types.boolean.Boolean"]
    """<p>True if you're able to update your service software version. False if you can't update your service software version.</p>"""
    cancellable: NotRequired["capo_opensearch.types.boolean.Boolean"]
    """<p> True if you're able to cancel your service software version update. False if you can't cancel your service software update.</p>"""
    update_status: NotRequired[
        "capo_opensearch.types.deployment_status.DeploymentStatus"
    ]
    """<p>The status of your service software update.</p>"""
    description: NotRequired["capo_opensearch.types.string.String"]
    """<p>A description of the service software update status.</p>"""
    automated_update_date: NotRequired[
        "capo_opensearch.types.deployment_close_date_time_stamp.DeploymentCloseDateTimeStamp"
    ]
    """<p>The timestamp, in Epoch time, until which you can manually request a service software update. After this date, we automatically update your service software.</p>"""
    optional_deployment: NotRequired["capo_opensearch.types.boolean.Boolean"]
    """<p>True if a service software is never automatically updated. False if a service software is automatically updated after the automated update date.</p>"""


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
        import capo_opensearch.types.deployment_status

        out["update_status"] = (
            capo_opensearch.types.deployment_status._deserialize_json(
                data["UpdateStatus"]
            )
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("AutomatedUpdateDate") is not None:
        import capo_opensearch.types.deployment_close_date_time_stamp

        out["automated_update_date"] = (
            capo_opensearch.types.deployment_close_date_time_stamp._deserialize_json(
                data["AutomatedUpdateDate"]
            )
        )
    if data.get("OptionalDeployment") is not None:
        out["optional_deployment"] = data["OptionalDeployment"]
    return out
