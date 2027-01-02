"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#NodeToNodeEncryptionOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.boolean


class NodeToNodeEncryptionOptions(TypedDict, closed=True):
    enabled: NotRequired["capo_elasticsearch_service.types.boolean.Boolean"]
    """<p>Specify true to enable node-to-node encryption.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: NodeToNodeEncryptionOptions) -> dict:
    out: dict = {}
    if "enabled" in value:
        out["Enabled"] = value["enabled"]
    return out


def _deserialize_json(data: dict) -> NodeToNodeEncryptionOptions:
    out: NodeToNodeEncryptionOptions = {}  # type: ignore[typeddict-item]
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    return out
