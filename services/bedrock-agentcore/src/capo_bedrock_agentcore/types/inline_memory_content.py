"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#InlineMemoryContent``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.ingest_payload_list


class InlineMemoryContent(TypedDict, closed=True):
    payload: "capo_bedrock_agentcore.types.ingest_payload_list.IngestPayloadList"
    """<p>The list of content payload items to ingest.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: InlineMemoryContent) -> dict:
    out: dict = {}
    import capo_bedrock_agentcore.types.ingest_payload_list

    out["payload"] = capo_bedrock_agentcore.types.ingest_payload_list._serialize_json(
        value["payload"]
    )
    return out


def _redact_sensitive(value: InlineMemoryContent) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "payload" in value:
        import capo_bedrock_agentcore.types.ingest_payload_list

        out["payload"] = (
            capo_bedrock_agentcore.types.ingest_payload_list._redact_sensitive(
                value["payload"]
            )
        )
    return out
