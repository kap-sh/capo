"""Generated from Smithy shape ``com.amazonaws.opensearch#InstanceTypeDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.availability_zone_list
    import capo_opensearch.types.boolean
    import capo_opensearch.types.instance_role_list
    import capo_opensearch.types.open_search_partition_instance_type


class InstanceTypeDetails(TypedDict, closed=True):
    instance_type: NotRequired[
        "capo_opensearch.types.open_search_partition_instance_type.OpenSearchPartitionInstanceType"
    ]
    """<p>The instance type.</p>"""
    encryption_enabled: NotRequired["capo_opensearch.types.boolean.Boolean"]
    """<p>Whether encryption at rest and node-to-node encryption are supported for the instance type.</p>"""
    cognito_enabled: NotRequired["capo_opensearch.types.boolean.Boolean"]
    """<p>Whether Amazon Cognito access is supported for the instance type.</p>"""
    app_logs_enabled: NotRequired["capo_opensearch.types.boolean.Boolean"]
    """<p>Whether logging is supported for the instance type.</p>"""
    advanced_security_enabled: NotRequired["capo_opensearch.types.boolean.Boolean"]
    """<p>Whether fine-grained access control is supported for the instance type.</p>"""
    warm_enabled: NotRequired["capo_opensearch.types.boolean.Boolean"]
    """<p>Whether UltraWarm is supported for the instance type.</p>"""
    instance_role: NotRequired[
        "capo_opensearch.types.instance_role_list.InstanceRoleList"
    ]
    """<p>Whether the instance acts as a data node, a dedicated master node, or an UltraWarm node.</p>"""
    availability_zones: NotRequired[
        "capo_opensearch.types.availability_zone_list.AvailabilityZoneList"
    ]
    """<p>The supported Availability Zones for the instance type.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InstanceTypeDetails:
    out: InstanceTypeDetails = {}  # type: ignore[typeddict-item]
    if data.get("InstanceType") is not None:
        import capo_opensearch.types.open_search_partition_instance_type

        out["instance_type"] = (
            capo_opensearch.types.open_search_partition_instance_type._deserialize_json(
                data["InstanceType"]
            )
        )
    if data.get("EncryptionEnabled") is not None:
        out["encryption_enabled"] = data["EncryptionEnabled"]
    if data.get("CognitoEnabled") is not None:
        out["cognito_enabled"] = data["CognitoEnabled"]
    if data.get("AppLogsEnabled") is not None:
        out["app_logs_enabled"] = data["AppLogsEnabled"]
    if data.get("AdvancedSecurityEnabled") is not None:
        out["advanced_security_enabled"] = data["AdvancedSecurityEnabled"]
    if data.get("WarmEnabled") is not None:
        out["warm_enabled"] = data["WarmEnabled"]
    if data.get("InstanceRole") is not None:
        import capo_opensearch.types.instance_role_list

        out["instance_role"] = (
            capo_opensearch.types.instance_role_list._deserialize_json(
                data["InstanceRole"]
            )
        )
    if data.get("AvailabilityZones") is not None:
        import capo_opensearch.types.availability_zone_list

        out["availability_zones"] = (
            capo_opensearch.types.availability_zone_list._deserialize_json(
                data["AvailabilityZones"]
            )
        )
    return out
