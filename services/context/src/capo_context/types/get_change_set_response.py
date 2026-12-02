"""Generated from Smithy shape ``com.amazonaws.context#GetChangeSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_context.types.access_control
    import capo_context.types.activity
    import capo_context.types.agent_context_identifier
    import capo_context.types.change_set_id
    import capo_context.types.change_set_status
    import capo_context.types.change_set_version_integer
    import capo_context.types.connection_arn
    import capo_context.types.status_reason


class GetChangeSetResponse(TypedDict, closed=True):
    agent_context_id: (
        "capo_context.types.agent_context_identifier.AgentContextIdentifier"
    )
    """<p>The agent context's ID.</p>"""
    status: "capo_context.types.change_set_status.ChangeSetStatus"
    """<p>The status of the change set. Valid values:</p> <ul> <li> <p> <code>DRAFT</code> - AWS Context is evaluating the change set against the agent context's curation policies.</p> </li> <li> <p> <code>PENDING</code> - Held for review as a curation proposal. While the change set is <code>PENDING</code>, you can remove operations from it with <code>UpdateChangeSet</code>.</p> </li> <li> <p> <code>AUTHORIZED</code> - The change set is approved, and AWS Context is applying it.</p> </li> <li> <p> <code>SUPPRESSED</code> - AWS Context won't apply the change set, because a curation policy denied it or its curation proposal was closed without approval.</p> </li> <li> <p> <code>PUBLISHED</code> - AWS Context applied the change set to the agent context.</p> </li> <li> <p> <code>FAILED</code> - AWS Context couldn't apply the change set.</p> </li> </ul> <p> <code>SUPPRESSED</code> and <code>PUBLISHED</code> are final. A <code>FAILED</code> change set can still change to <code>PUBLISHED</code> or <code>PENDING</code> if AWS Context retries applying it. New values can be added, so handle a status that you don't recognize.</p>"""
    created_at: "datetime.datetime"
    """<p>The date and time when the change set was created.</p>"""
    updated_at: "datetime.datetime"
    """<p>The date and time when the change set was last updated, such as when its status changed or its operations were edited.</p>"""
    access_control: NotRequired["capo_context.types.access_control.AccessControl"]
    """<p>See <code>AccessControl</code>. The service returns it on every item.</p> <p>Valid values:</p> <ul> <li> <p> <code>ACL_RESTRICTED</code> - Only an allowed end user can read the content (its operations), and the change set can't be edited. Every caller can read its metadata, and its proposal's <code>title</code> names no nodes or edges.</p> </li> <li> <p> <code>NO_ACL</code> - Every caller can read the content.</p> </li> </ul>"""
    generated_by: NotRequired["capo_context.types.activity.Activity"]
    """<p>The activity that generated the change set. A change set that an <code>IMPORT_ONTOLOGY</code> task writes carries <code>IMPORT_ONTOLOGY_TASK</code>, and one that a <code>CreateChangeSet</code> call makes carries <code>DIRECT_MODIFICATION</code>. A sync of a connected data source's own metadata, such as an AWS Glue Data Catalog sync, carries <code>DATA_SOURCE_INGESTION</code>. To list the change sets that carry a value, filter <code>ListChangeSets</code> on it.</p> <p>This member can be absent, so handle a change set that has no activity. For example, it's absent on a change set that records a connection's removal, on a change set that AWS Context wrote when it loaded an ontology's schema, and on a change set whose activity this API version doesn't recognize.</p>"""
    status_reason: NotRequired["capo_context.types.status_reason.StatusReason"]
    """<p>Why AWS Context created or closed the change set, for example because a connection was removed from the agent context. AWS Context keeps it across later status changes, including a curator's decision. Absent when AWS Context gave no reason.</p>"""
    id: "capo_context.types.change_set_id.ChangeSetId"
    """<p>The change set's opaque instance ID. Requests take it as <code>changeSetId</code>.</p>"""
    change_set_version: NotRequired[
        "capo_context.types.change_set_version_integer.ChangeSetVersionInteger"
    ]
    """<p>The change set's latest version. Pass it to <code>UpdateChangeSet</code>. Each version is immutable. The number increases by one on each edit and each status change.</p>"""
    connection_arn: NotRequired["capo_context.types.connection_arn.ConnectionArn"]
    """<p>The ARN of the connection that produced this change set. Absent for a change that no connection produced, such as a direct <code>CreateChangeSet</code> call, and for every <code>ACL_RESTRICTED</code> change set, because the connection would identify the source of the restricted content.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetChangeSetResponse) -> dict:
    out: dict = {}
    out["agentContextId"] = value["agent_context_id"]
    import capo_context.types.change_set_status

    out["status"] = capo_context.types.change_set_status.serialize_cbor(value["status"])
    import capo_context.types._prelude.timestamp

    out["createdAt"] = capo_context.types._prelude.timestamp.serialize_cbor(
        value["created_at"]
    )
    import capo_context.types._prelude.timestamp

    out["updatedAt"] = capo_context.types._prelude.timestamp.serialize_cbor(
        value["updated_at"]
    )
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
    if "status_reason" in value:
        import capo_context.types.status_reason

        out["statusReason"] = capo_context.types.status_reason.serialize_cbor(
            value["status_reason"]
        )
    out["id"] = value["id"]
    if "change_set_version" in value:
        out["changeSetVersion"] = value["change_set_version"]
    if "connection_arn" in value:
        out["connectionArn"] = value["connection_arn"]
    return out


def deserialize_cbor(data: dict) -> GetChangeSetResponse:
    out: GetChangeSetResponse = {}  # type: ignore[typeddict-item]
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
    if data.get("createdAt") is not None:
        import capo_context.types._prelude.timestamp

        out["created_at"] = capo_context.types._prelude.timestamp.deserialize_cbor(
            data["createdAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_context.types._prelude.timestamp

        out["updated_at"] = capo_context.types._prelude.timestamp.deserialize_cbor(
            data["updatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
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
    if data.get("statusReason") is not None:
        import capo_context.types.status_reason

        out["status_reason"] = capo_context.types.status_reason.deserialize_cbor(
            data["statusReason"]
        )
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("changeSetVersion") is not None:
        out["change_set_version"] = data["changeSetVersion"]
    if data.get("connectionArn") is not None:
        out["connection_arn"] = data["connectionArn"]
    return out
