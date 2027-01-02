"""Generated from Smithy shape ``com.amazonaws.redshift#InboundIntegrationsMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.inbound_integration_list
    import capo_redshift.types.string


class InboundIntegrationsMessage(TypedDict, closed=True):
    marker: NotRequired["capo_redshift.types.string.String"]
    """<p>A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned marker value in the <code>Marker</code> parameter and retrying the command. If the <code>Marker</code> field is empty, all response records have been retrieved for the request. </p>"""
    inbound_integrations: NotRequired[
        "capo_redshift.types.inbound_integration_list.InboundIntegrationList"
    ]
    """<p>A list of <a>InboundIntegration</a> instances.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> InboundIntegrationsMessage:
    out: InboundIntegrationsMessage = {}  # type: ignore[typeddict-item]
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    child_inbound_integrations = el.find("InboundIntegrations")
    if child_inbound_integrations is not None:
        import capo_redshift.types.inbound_integration_list

        out["inbound_integrations"] = (
            capo_redshift.types.inbound_integration_list._deserialize_query(
                child_inbound_integrations
            )
        )
    return out
