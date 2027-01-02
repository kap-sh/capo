"""Generated from Smithy shape ``com.amazonaws.proton#GetServiceInstanceSyncStatusInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_proton.types.resource_name


class GetServiceInstanceSyncStatusInput(TypedDict, closed=True):
    service_name: "capo_proton.types.resource_name.ResourceName"
    """<p>The name of the service that the service instance belongs to.</p>"""
    service_instance_name: "capo_proton.types.resource_name.ResourceName"
    """<p>The name of the service instance that you want the sync status input for.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetServiceInstanceSyncStatusInput) -> dict:
    out: dict = {}
    out["serviceName"] = value["service_name"]
    out["serviceInstanceName"] = value["service_instance_name"]
    return out
