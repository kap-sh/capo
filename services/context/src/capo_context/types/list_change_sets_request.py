"""Generated from Smithy shape ``com.amazonaws.context#ListChangeSetsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.access_control
    import capo_context.types.activity
    import capo_context.types.agent_context_identifier
    import capo_context.types.change_set_status
    import capo_context.types.max_results
    import capo_context.types.pagination_token


class ListChangeSetsRequest(TypedDict, closed=True):
    agent_context_id: (
        "capo_context.types.agent_context_identifier.AgentContextIdentifier"
    )
    """<p>The agent context whose change sets you want to list, by its ID or ARN.</p>"""
    status: "capo_context.types.change_set_status.ChangeSetStatus"
    """<p>The status of the change sets to list, for example <code>PUBLISHED</code>. Required. A request lists one status, so to list several statuses, make one request for each. If you specify a value that isn't listed, the request fails with <code>ValidationException</code>.</p>"""
    access_control: NotRequired["capo_context.types.access_control.AccessControl"]
    """<p>The <code>accessControl</code> value to list change sets for. If you omit it, every change set in the status is listed, each with its <code>accessControl</code>. If you specify a value that isn't listed, the request fails with <code>ValidationException</code>.</p> <p>Valid values:</p> <ul> <li> <p> <code>ACL_RESTRICTED</code> - Only an allowed end user can read the content (its operations), and the change set can't be edited. Every caller can read its metadata, and its proposal's <code>title</code> names no nodes or edges.</p> </li> <li> <p> <code>NO_ACL</code> - Every caller can read the content.</p> </li> </ul>"""
    generated_by: NotRequired["capo_context.types.activity.Activity"]
    """<p>The activity that generated the change sets to list, for example <code>ENTITY_RESOLUTION</code>. If you omit it, change sets from every activity are listed. If you specify a value that isn't listed, the request fails with <code>ValidationException</code>. A change set without a <code>generatedBy</code>, for example one that AWS Context wrote when it loaded an ontology's schema, matches no value.</p> <p>Valid values:</p> <ul> <li> <p> <code>DATA_SOURCE_EXTRACTION</code> - AWS Context extracted the content from a connected data source with a model, for example from the documents of an Amazon Bedrock knowledge base.</p> </li> <li> <p> <code>DATA_SOURCE_INGESTION</code> - AWS Context ingested content from a connected data source as a repeatable projection of the source, such as an AWS Glue Data Catalog sync.</p> </li> <li> <p> <code>ENTITY_RESOLUTION</code> - AWS Context merged duplicate entities into one canonical entity.</p> </li> <li> <p> <code>ONTOLOGY_GROUNDING</code> - AWS Context linked an ontology class to the data entities that instantiate it.</p> </li> <li> <p> <code>TRACE_ANALYSIS</code> - AWS Context derived skills and instructions from recorded agent sessions.</p> </li> <li> <p> <code>IMPORT_DATA_DICTIONARY_TASK</code> - An <code>IMPORT_DATA_DICTIONARY</code> task wrote the content. Change sets from earlier <code>IMPORT_VERIFIED_QUERIES</code> tasks can also carry this value.</p> </li> <li> <p> <code>IMPORT_VERIFIED_QUERIES_TASK</code> - An <code>IMPORT_VERIFIED_QUERIES</code> task wrote the content.</p> </li> <li> <p> <code>IMPORT_ONTOLOGY_TASK</code> - An <code>IMPORT_ONTOLOGY</code> task imported an ontology.</p> </li> <li> <p> <code>DIRECT_MODIFICATION</code> - A person, an agent, or an application called <code>CreateChangeSet</code> directly.</p> </li> </ul>"""
    max_results: NotRequired["capo_context.types.max_results.MaxResults"]
    """<p>Maximum number of results per page (upper bound, not a target). The service might return fewer.</p>"""
    next_token: NotRequired["capo_context.types.pagination_token.PaginationToken"]
    """<p>Opaque pagination cursor from a prior response. Omit for the first page.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListChangeSetsRequest) -> dict:
    out: dict = {}
    out["agentContextId"] = value["agent_context_id"]
    import capo_context.types.change_set_status

    out["status"] = capo_context.types.change_set_status.serialize_cbor(value["status"])
    if "access_control" in value:
        import capo_context.types.access_control

        out["accessControl"] = capo_context.types.access_control.serialize_cbor(
            value["access_control"]
        )
    if "generated_by" in value:
        import capo_context.types.activity

        out["generatedBy"] = capo_context.types.activity.serialize_cbor(
            value["generated_by"]
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListChangeSetsRequest:
    out: ListChangeSetsRequest = {}  # type: ignore[typeddict-item]
    if data.get("agentContextId") is not None:
        out["agent_context_id"] = data["agentContextId"]
    else:
        out["agent_context_id"] = ""
    if data.get("status") is not None:
        import capo_context.types.change_set_status

        out["status"] = capo_context.types.change_set_status.deserialize_cbor(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_context.types.change_set_status.ChangeSetStatus", ""
        )
    if data.get("accessControl") is not None:
        import capo_context.types.access_control

        out["access_control"] = capo_context.types.access_control.deserialize_cbor(
            data["accessControl"]
        )
    if data.get("generatedBy") is not None:
        import capo_context.types.activity

        out["generated_by"] = capo_context.types.activity.deserialize_cbor(
            data["generatedBy"]
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
