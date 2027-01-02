"""Generated from Smithy shape ``com.amazonaws.securityhub#DeleteConnectorV2Request``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class DeleteConnectorV2Request(TypedDict, closed=True):
    connector_id: "capo_securityhub.types.non_empty_string.NonEmptyString"
    """<p>The UUID of the connectorV2 to identify connectorV2 resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteConnectorV2Request) -> dict:
    out: dict = {}
    return out
