"""Generated from Smithy shape ``com.amazonaws.securityhub#ListConnectorsV2Request``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.connector_provider_name
    import capo_securityhub.types.connector_status
    import capo_securityhub.types.enablement_status
    import capo_securityhub.types.max_results
    import capo_securityhub.types.next_token


class ListConnectorsV2Request(TypedDict, closed=True):
    next_token: NotRequired["capo_securityhub.types.next_token.NextToken"]
    """<p>The pagination token per the Amazon Web Services Pagination standard</p>"""
    max_results: NotRequired["capo_securityhub.types.max_results.MaxResults"]
    """<p>The maximum number of results to be returned.</p>"""
    provider_name: NotRequired[
        "capo_securityhub.types.connector_provider_name.ConnectorProviderName"
    ]
    """<p>The name of the third-party provider.</p>"""
    connector_status: NotRequired[
        "capo_securityhub.types.connector_status.ConnectorStatus"
    ]
    """<p>The status for the connectorV2.</p>"""
    enablement_status: NotRequired[
        "capo_securityhub.types.enablement_status.EnablementStatus"
    ]
    """<p>The enablement status to filter connectors by.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListConnectorsV2Request) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListConnectorsV2Request:
    out: ListConnectorsV2Request = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("ProviderName") is not None:
        import capo_securityhub.types.connector_provider_name

        out["provider_name"] = (
            capo_securityhub.types.connector_provider_name.deserialize_json(
                data["ProviderName"]
            )
        )
    if data.get("ConnectorStatus") is not None:
        import capo_securityhub.types.connector_status

        out["connector_status"] = (
            capo_securityhub.types.connector_status.deserialize_json(
                data["ConnectorStatus"]
            )
        )
    if data.get("EnablementStatus") is not None:
        import capo_securityhub.types.enablement_status

        out["enablement_status"] = (
            capo_securityhub.types.enablement_status.deserialize_json(
                data["EnablementStatus"]
            )
        )
    return out
