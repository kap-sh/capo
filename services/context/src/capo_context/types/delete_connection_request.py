"""Generated from Smithy shape ``com.amazonaws.context#DeleteConnectionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.connection_identifier
    import capo_context.types.deletion_mode


class DeleteConnectionRequest(TypedDict, closed=True):
    connection_id: "capo_context.types.connection_identifier.ConnectionIdentifier"
    """<p>The connection to delete, by its ID (which starts with <code>conn-</code>) or its ARN.</p>"""
    deletion_mode: NotRequired["capo_context.types.deletion_mode.DeletionMode"]
    """<p>Specifies what happens to the connectivity resources behind the connection: the AWS Glue connection, whether AWS Context created it or you specified an existing one. AWS Context keeps the AWS Glue connections named in <code>glueConnectionMappings</code>. This member doesn't affect agent context content. To remove the connection's content from an agent context, remove the connection from the agent context with UpdateAgentContext. AWS Context never changes your source data. If you omit it, the default is <code>RETAIN</code>. It has no effect on <code>GLUE_DATA_CATALOG</code> and <code>BEDROCK_KNOWLEDGE_BASE</code> connections.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteConnectionRequest) -> dict:
    out: dict = {}
    out["connectionId"] = value["connection_id"]
    if "deletion_mode" in value:
        import capo_context.types.deletion_mode

        out["deletionMode"] = capo_context.types.deletion_mode.serialize_cbor(
            value["deletion_mode"]
        )
    return out


def deserialize_cbor(data: dict) -> DeleteConnectionRequest:
    out: DeleteConnectionRequest = {}  # type: ignore[typeddict-item]
    if data.get("connectionId") is not None:
        out["connection_id"] = data["connectionId"]
    else:
        out["connection_id"] = ""
    if data.get("deletionMode") is not None:
        import capo_context.types.deletion_mode

        out["deletion_mode"] = capo_context.types.deletion_mode.deserialize_cbor(
            data["deletionMode"]
        )
    return out
