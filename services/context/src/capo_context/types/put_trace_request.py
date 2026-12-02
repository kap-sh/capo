"""Generated from Smithy shape ``com.amazonaws.context#PutTraceRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.access_control_config
    import capo_context.types.agent_context_only_arn_list
    import capo_context.types.client_token
    import capo_context.types.session_id
    import capo_context.types.trace_document_list
    import capo_context.types.trace_format
    import capo_context.types.trace_metadata


class PutTraceRequest(TypedDict, closed=True):
    session_id: NotRequired["capo_context.types.session_id.SessionId"]
    """<p>The agent session this trace belongs to and the grouping key: multiple PutTrace calls with the same <code>sessionId</code> are one session. Optional. If you omit it, the service generates one and returns it in the response. It is not the <code>traceId</code>: an OTLP batch carries many trace_ids under one session.</p>"""
    client_token: NotRequired["capo_context.types.client_token.ClientToken"]
    """<p>Makes the call idempotent. A retry with the same token and the same request returns the same <code>sessionId</code> and does not write the traces again. Reusing the token fails with <code>ValidationException</code> if the request is different, or if another caller reuses it when <code>accessControlConfig</code> names no entries. A token is honored for 8 hours after its first use. When <code>accessControlConfig</code> names no entries and the caller's end user cannot be resolved at the time of the retry, the retry fails with <code>ValidationException</code> even if the first attempt stored traces. To complete them, resend with explicit entries under a new token.</p>"""
    format: "capo_context.types.trace_format.TraceFormat"
    """<p>The format of the documents in <code>traceDocuments</code>. Valid values:</p> <ul> <li> <p> <code>OTEL</code> - OpenTelemetry traces in OTLP/JSON.</p> </li> <li> <p> <code>ANTHROPIC</code> - Claude Code session logs, one log line per document.</p> </li> <li> <p> <code>BEDROCK_CONVERSE</code> - Amazon Bedrock Converse messages, one message (<code>role</code> and <code>content</code>) per document, in conversation order.</p> </li> <li> <p> <code>KIRO</code> - Kiro IDE or Kiro CLI session logs.</p> </li> </ul>"""
    trace_documents: "capo_context.types.trace_document_list.TraceDocumentList"
    """<p>The raw trace documents, in the trace schema that <code>format</code> selects. You can send 1–100 documents per call, and each document can be up to 5 MiB (5,242,880 bytes) before encoding. If you use an AWS SDK, pass each document's raw bytes. If you call PutTrace through the agent context's MCP server or another JSON client, send each document as a base64-encoded string.</p>"""
    agent_context_arns: (
        "capo_context.types.agent_context_only_arn_list.AgentContextOnlyArnList"
    )
    """<p>The ARNs of the agent contexts that the traces are about: 1–10 <code>agent-context/</code> ARNs that name at most 5 distinct agent contexts, in this Region and partition, all in your account. If you name more, the request fails with <code>ValidationException</code>. AWS Context authorizes <code>context:PutTrace</code> once for each agent context. If any authorization is denied, the whole call fails with <code>AccessDeniedException</code>, and nothing is stored. After authorization, if trace analysis is disabled for an agent context, the call fails with <code>ValidationException</code>, and nothing is stored.</p>"""
    trace_metadata: NotRequired["capo_context.types.trace_metadata.TraceMetadata"]
    """<p>Client-supplied key-value pairs, stored with the traces as-is. The key <code>analysisMode</code> is reserved. A request that sets it fails with <code>AccessDeniedException</code>.</p>"""
    access_control_config: NotRequired[
        "capo_context.types.access_control_config.AccessControlConfig"
    ]
    """<p>The principals who can see the insights that AWS Context generates from the traces. If you provide entries, the caller is not included unless an entry names it.</p> <p>If you provide no entries (<code>accessControlConfig</code> absent, or <code>accessControlList</code> absent or empty), only the end user that the caller's trusted identity propagation session names can see the insights. If the session names no end user, or there is no session, the call fails with <code>ValidationException</code> and stores nothing. In that case, name the principals, or send <code>ALLOW</code> for <code>*</code> so that every reader of the agent contexts can see the insights.</p> <p>An entry other than <code>*</code> without <code>principalType</code>, a <code>principalId</code> that is not valid Unicode, or entries that total more than 65,536 bytes of UTF-8 are rejected with <code>ValidationException</code>. AWS Context stores principal IDs as given and does not verify them against a directory. A session's access control is the union of its traces' entries. A call that would take that union over 100 entries, or over 65,536 bytes of UTF-8, fails with <code>ValidationException</code> and stores nothing.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: PutTraceRequest) -> dict:
    out: dict = {}
    if "session_id" in value:
        out["sessionId"] = value["session_id"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    import capo_context.types.trace_format

    out["format"] = capo_context.types.trace_format.serialize_cbor(value["format"])
    import capo_context.types.trace_document_list

    out["traceDocuments"] = capo_context.types.trace_document_list.serialize_cbor(
        value["trace_documents"]
    )
    import capo_context.types.agent_context_only_arn_list

    out["agentContextArns"] = (
        capo_context.types.agent_context_only_arn_list.serialize_cbor(
            value["agent_context_arns"]
        )
    )
    if "trace_metadata" in value:
        import capo_context.types.trace_metadata

        out["traceMetadata"] = capo_context.types.trace_metadata.serialize_cbor(
            value["trace_metadata"]
        )
    if "access_control_config" in value:
        import capo_context.types.access_control_config

        out["accessControlConfig"] = (
            capo_context.types.access_control_config.serialize_cbor(
                value["access_control_config"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> PutTraceRequest:
    out: PutTraceRequest = {}  # type: ignore[typeddict-item]
    if data.get("sessionId") is not None:
        out["session_id"] = data["sessionId"]
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    if data.get("format") is not None:
        import capo_context.types.trace_format

        out["format"] = capo_context.types.trace_format.deserialize_cbor(data["format"])
    else:
        import typing

        out["format"] = typing.cast("capo_context.types.trace_format.TraceFormat", "")
    if data.get("traceDocuments") is not None:
        import capo_context.types.trace_document_list

        out["trace_documents"] = (
            capo_context.types.trace_document_list.deserialize_cbor(
                data["traceDocuments"]
            )
        )
    else:
        out["trace_documents"] = []
    if data.get("agentContextArns") is not None:
        import capo_context.types.agent_context_only_arn_list

        out["agent_context_arns"] = (
            capo_context.types.agent_context_only_arn_list.deserialize_cbor(
                data["agentContextArns"]
            )
        )
    else:
        out["agent_context_arns"] = []
    if data.get("traceMetadata") is not None:
        import capo_context.types.trace_metadata

        out["trace_metadata"] = capo_context.types.trace_metadata.deserialize_cbor(
            data["traceMetadata"]
        )
    if data.get("accessControlConfig") is not None:
        import capo_context.types.access_control_config

        out["access_control_config"] = (
            capo_context.types.access_control_config.deserialize_cbor(
                data["accessControlConfig"]
            )
        )
    return out


def redact_sensitive(value: PutTraceRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "trace_documents" in value:
        import capo_context.types.trace_document_list

        out["trace_documents"] = (
            capo_context.types.trace_document_list.redact_sensitive(
                value["trace_documents"]
            )
        )
    if "trace_metadata" in value:
        out["trace_metadata"] = "*** Sensitive Data Redacted ***"
    if "access_control_config" in value:
        import capo_context.types.access_control_config

        out["access_control_config"] = (
            capo_context.types.access_control_config.redact_sensitive(
                value["access_control_config"]
            )
        )
    return out
