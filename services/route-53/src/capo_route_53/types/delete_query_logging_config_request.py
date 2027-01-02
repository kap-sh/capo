"""Generated from Smithy shape ``com.amazonaws.route53#DeleteQueryLoggingConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.query_logging_config_id


class DeleteQueryLoggingConfigRequest(TypedDict, closed=True):
    id: "capo_route_53.types.query_logging_config_id.QueryLoggingConfigId"
    """<p>The ID of the configuration that you want to delete. </p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: DeleteQueryLoggingConfigRequest, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)
