"""Generated from Smithy shape ``com.amazonaws.securityhub#CreateConnectorV2Response``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.connector_status
    import capo_securityhub.types.enablement_status
    import capo_securityhub.types.non_empty_string


class CreateConnectorV2Response(TypedDict, closed=True):
    connector_arn: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The Amazon Resource Name (ARN) of the connectorV2.</p>"""
    connector_id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The UUID of the connectorV2 to identify connectorV2 resource.</p>"""
    auth_url: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The Url provide to customers for OAuth auth code flow.</p>"""
    connector_status: NotRequired[
        "capo_securityhub.types.connector_status.ConnectorStatus"
    ]
    """<p>The current status of the connectorV2.</p>"""
    enablement_status: NotRequired[
        "capo_securityhub.types.enablement_status.EnablementStatus"
    ]
    """<p>The enablement status of the connector after creation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateConnectorV2Response:
    out: CreateConnectorV2Response = {}  # type: ignore[typeddict-item]
    if data.get("ConnectorArn") is not None:
        out["connector_arn"] = data["ConnectorArn"]
    if data.get("ConnectorId") is not None:
        out["connector_id"] = data["ConnectorId"]
    if data.get("AuthUrl") is not None:
        out["auth_url"] = data["AuthUrl"]
    if data.get("ConnectorStatus") is not None:
        import capo_securityhub.types.connector_status

        out["connector_status"] = (
            capo_securityhub.types.connector_status._deserialize_json(
                data["ConnectorStatus"]
            )
        )
    if data.get("EnablementStatus") is not None:
        import capo_securityhub.types.enablement_status

        out["enablement_status"] = (
            capo_securityhub.types.enablement_status._deserialize_json(
                data["EnablementStatus"]
            )
        )
    return out
