"""Generated from Smithy shape ``com.amazonaws.securityhub#GetConnectorV2Response``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.enablement_status
    import capo_securityhub.types.health_check
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.provider_detail
    import capo_securityhub.types.timestamp


class GetConnectorV2Response(TypedDict, closed=True):
    connector_arn: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The Amazon Resource Name (ARN) of the connectorV2.</p>"""
    connector_id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The UUID of the connectorV2 to identify connectorV2 resource.</p>"""
    name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The name of the connectorV2.</p>"""
    description: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The description of the connectorV2.</p>"""
    kms_key_arn: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The Amazon Resource Name (ARN) of KMS key used for the connectorV2.</p>"""
    created_at: NotRequired["capo_securityhub.types.timestamp.Timestamp"]
    """<p>ISO 8601 UTC timestamp for the time create the connectorV2.</p>"""
    last_updated_at: NotRequired["capo_securityhub.types.timestamp.Timestamp"]
    """<p>ISO 8601 UTC timestamp for the time update the connectorV2 connectorStatus.</p>"""
    health: NotRequired["capo_securityhub.types.health_check.HealthCheck"]
    """<p>The current health status for connectorV2</p>"""
    provider_detail: NotRequired[
        "capo_securityhub.types.provider_detail.ProviderDetail"
    ]
    """<p>The third-party provider detail for a service configuration.</p>"""
    enablement_status: NotRequired[
        "capo_securityhub.types.enablement_status.EnablementStatus"
    ]
    """<p>The enablement status of the connector.</p>"""
    enablement_status_reason: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The reason for the current enablement status. Provides additional context when the connector is in a failed state.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetConnectorV2Response:
    out: GetConnectorV2Response = {}  # type: ignore[typeddict-item]
    if data.get("ConnectorArn") is not None:
        out["connector_arn"] = data["ConnectorArn"]
    if data.get("ConnectorId") is not None:
        out["connector_id"] = data["ConnectorId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("KmsKeyArn") is not None:
        out["kms_key_arn"] = data["KmsKeyArn"]
    if data.get("CreatedAt") is not None:
        import capo_securityhub.types.timestamp

        out["created_at"] = capo_securityhub.types.timestamp._deserialize_json(
            data["CreatedAt"]
        )
    if data.get("LastUpdatedAt") is not None:
        import capo_securityhub.types.timestamp

        out["last_updated_at"] = capo_securityhub.types.timestamp._deserialize_json(
            data["LastUpdatedAt"]
        )
    if data.get("Health") is not None:
        import capo_securityhub.types.health_check

        out["health"] = capo_securityhub.types.health_check._deserialize_json(
            data["Health"]
        )
    if data.get("ProviderDetail") is not None:
        import capo_securityhub.types.provider_detail

        out["provider_detail"] = (
            capo_securityhub.types.provider_detail._deserialize_json(
                data["ProviderDetail"]
            )
        )
    if data.get("EnablementStatus") is not None:
        import capo_securityhub.types.enablement_status

        out["enablement_status"] = (
            capo_securityhub.types.enablement_status._deserialize_json(
                data["EnablementStatus"]
            )
        )
    if data.get("EnablementStatusReason") is not None:
        out["enablement_status_reason"] = data["EnablementStatusReason"]
    return out
