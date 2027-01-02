"""Generated from Smithy shape ``com.amazonaws.route53#DeleteQueryLoggingConfigResponse``."""

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element


class DeleteQueryLoggingConfigResponse(TypedDict, closed=True):
    pass


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> DeleteQueryLoggingConfigResponse:
    out: DeleteQueryLoggingConfigResponse = {}  # type: ignore[typeddict-item]
    return out
