"""Generated from Smithy shape ``com.amazonaws.securityhub#UpdateConnectorV2Request``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.provider_update_configuration


class UpdateConnectorV2Request(TypedDict, closed=True):
    connector_id: "capo_securityhub.types.non_empty_string.NonEmptyString"
    """<p>The UUID of the connectorV2 to identify connectorV2 resource.</p>"""
    description: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The description of the connectorV2.</p>"""
    provider: NotRequired[
        "capo_securityhub.types.provider_update_configuration.ProviderUpdateConfiguration"
    ]
    """<p>The third-party provider’s service configuration.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateConnectorV2Request) -> dict:
    out: dict = {}
    if "description" in value:
        out["Description"] = value["description"]
    if "provider" in value:
        import capo_securityhub.types.provider_update_configuration

        out["Provider"] = (
            capo_securityhub.types.provider_update_configuration.serialize_json(
                value["provider"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdateConnectorV2Request:
    out: UpdateConnectorV2Request = {}  # type: ignore[typeddict-item]
    if data.get("ConnectorId") is not None:
        out["connector_id"] = data["ConnectorId"]
    else:
        out["connector_id"] = ""
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Provider") is not None:
        import capo_securityhub.types.provider_update_configuration

        out["provider"] = (
            capo_securityhub.types.provider_update_configuration.deserialize_json(
                data["Provider"]
            )
        )
    return out
