"""Generated from Smithy shape ``com.amazonaws.securityhub#ProviderSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.connector_provider_name
    import capo_securityhub.types.connector_status
    import capo_securityhub.types.provider_detail


class ProviderSummary(TypedDict, closed=True):
    provider_name: NotRequired[
        "capo_securityhub.types.connector_provider_name.ConnectorProviderName"
    ]
    """<p>The name of the provider.</p>"""
    connector_status: NotRequired[
        "capo_securityhub.types.connector_status.ConnectorStatus"
    ]
    """<p>The status for the connectorV2.</p>"""
    provider_configuration: NotRequired[
        "capo_securityhub.types.provider_detail.ProviderDetail"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProviderSummary:
    out: ProviderSummary = {}  # type: ignore[typeddict-item]
    if data.get("ProviderName") is not None:
        import capo_securityhub.types.connector_provider_name

        out["provider_name"] = (
            capo_securityhub.types.connector_provider_name._deserialize_json(
                data["ProviderName"]
            )
        )
    if data.get("ConnectorStatus") is not None:
        import capo_securityhub.types.connector_status

        out["connector_status"] = (
            capo_securityhub.types.connector_status._deserialize_json(
                data["ConnectorStatus"]
            )
        )
    if data.get("ProviderConfiguration") is not None:
        import capo_securityhub.types.provider_detail

        out["provider_configuration"] = (
            capo_securityhub.types.provider_detail._deserialize_json(
                data["ProviderConfiguration"]
            )
        )
    return out
