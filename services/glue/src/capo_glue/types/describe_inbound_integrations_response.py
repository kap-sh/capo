"""Generated from Smithy shape ``com.amazonaws.glue#DescribeInboundIntegrationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.inbound_integrations_list
    import capo_glue.types.string128


class DescribeInboundIntegrationsResponse(TypedDict, closed=True):
    inbound_integrations: NotRequired[
        "capo_glue.types.inbound_integrations_list.InboundIntegrationsList"
    ]
    """<p>A list of inbound integrations.</p>"""
    marker: NotRequired["capo_glue.types.string128.String128"]
    """<p>A value that indicates the starting point for the next set of response records in a subsequent request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeInboundIntegrationsResponse:
    out: DescribeInboundIntegrationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("InboundIntegrations") is not None:
        import capo_glue.types.inbound_integrations_list

        out["inbound_integrations"] = (
            capo_glue.types.inbound_integrations_list._deserialize_aws_json_1_1(
                data["InboundIntegrations"]
            )
        )
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    return out
