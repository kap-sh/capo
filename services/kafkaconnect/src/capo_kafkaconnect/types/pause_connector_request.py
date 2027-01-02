"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#PauseConnectorRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.__string


class PauseConnectorRequest(TypedDict, closed=True):
    connector_arn: "capo_kafkaconnect.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) of the connector that you want to pause.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PauseConnectorRequest) -> dict:
    out: dict = {}
    return out
