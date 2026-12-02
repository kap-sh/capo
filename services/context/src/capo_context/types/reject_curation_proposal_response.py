"""Generated from Smithy shape ``com.amazonaws.context#RejectCurationProposalResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_context.types.access_control
    import capo_context.types.activity
    import capo_context.types.agent_context_identifier
    import capo_context.types.change_set_id
    import capo_context.types.curation_proposal_id
    import capo_context.types.curation_proposal_revision
    import capo_context.types.curation_proposal_status
    import capo_context.types.status_reason
    import capo_context.types.status_reason_code
    import capo_context.types.triggering_policy_list


class RejectCurationProposalResponse(TypedDict, closed=True):
    change_set_id: "capo_context.types.change_set_id.ChangeSetId"
    """<p>The change set this proposal reviews. UpdateChangeSet edits that change set in place, so this ID never changes.</p>"""
    title: NotRequired["str"]
    """<p>A one-line English title that AWS Context composes for the proposal, at most 1,024 characters. For example, <code>Add 'orders' and 2 more entities, and 20 relationships</code>, <code>Add 'orders → customers' and 2 more relationships</code>, or <code>Associate ontology 'my-ontology' version 2</code>. The title names the lead node (the node that starts the most edges, otherwise the first node) by its name, or by its ID if it has no name. For an edge-only change, it names the lead relationship's two node IDs. For an ontology load, it names the ontology ID and version. The title is for display only. It is not translated and is not meant to be parsed.</p> <p>For an <code>ACL_RESTRICTED</code> change set (see <code>accessControl</code>), the title contains only the verb and the counts, with no node, edge, type, or ontology. The title is absent when the change set is unreadable or has nothing to describe, such as a change set that records a connection's removal. A node name or ID, ontology ID, or ontology version longer than 128 characters is truncated to 128 characters, ending in <code>…</code>.</p>"""
    generated_by: NotRequired["capo_context.types.activity.Activity"]
    """<p>The activity that generated the change set (see <code>Activity</code>). This member can be absent, so handle a proposal that has no activity. For example, it's absent when the change set is unreadable, when AWS Context wrote the change set to load an ontology's schema, when the change set records a connection's removal, and when this API version doesn't recognize the activity.</p>"""
    revision_id: (
        "capo_context.types.curation_proposal_revision.CurationProposalRevision"
    )
    """<p>An opaque revision token. Pass it back as <code>revisionId</code> when you accept or reject the proposal.</p>"""
    status: "capo_context.types.curation_proposal_status.CurationProposalStatus"
    """<p>The status of the curation proposal, such as <code>PENDING_REVIEW</code> while it waits for a decision, <code>APPROVED</code> or <code>REJECTED</code> once it is decided, or <code>ARCHIVED</code> when the connection that produced it was removed from the agent context. New values can be added, so handle a status that you don't recognize.</p> <p>Valid values:</p> <ul> <li> <p> <code>PENDING_REVIEW</code> - Waiting for a curator's decision. The only status Accept and Reject act on.</p> </li> <li> <p> <code>APPROVED</code> - A curator accepted it. Its change set is published or publishing.</p> </li> <li> <p> <code>REJECTED</code> - Closed without applying its change set: a curator rejected it, or the service did when a holding policy's review window passed with no decision (<code>statusReasonCode</code> REQUEST_EXPIRED).</p> </li> <li> <p> <code>SUPERSEDED</code> - A newer proposal for the same document replaced it.</p> </li> <li> <p> <code>FAILED</code> - The proposal was accepted, but publishing its change set failed. This status is final. To apply the change, submit it again.</p> </li> <li> <p> <code>PUBLISHING</code> - Accepted and publishing asynchronously (an ontology-schema publish). The status then changes to APPROVED or FAILED.</p> </li> <li> <p> <code>ARCHIVED</code> - The connection that produced it was removed from the agent context. <code>statusReason.code</code> is CONNECTION_REMOVED.</p> </li> </ul>"""
    status_reason_code: NotRequired[
        "capo_context.types.status_reason_code.StatusReasonCode"
    ]
    """<p>Why the service decided the proposal, when it did: REQUEST_EXPIRED when a holding policy's auto-reject window passed with no decision. Absent when a curator decided it.</p> <p>Valid values:</p> <ul> <li> <p> <code>REQUEST_EXPIRED</code> - The auto-reject window of a policy that held the proposal passed with no decision, so the service rejected it.</p> </li> <li> <p> <code>CONNECTION_REMOVED</code> - The connection was removed from the agent context. AWS Context removes the data that only that connection produced, and archives the connection's pending proposals.</p> </li> </ul>"""
    access_control: NotRequired["capo_context.types.access_control.AccessControl"]
    """<p>Who can read the authorizing change set's content. See <code>AccessControl</code>. If the value is <code>ACL_RESTRICTED</code>, <code>ListChangeSetOperations</code> on <code>changeSetId</code> returns the operations only to an allowed end user. Any other caller gets <code>AccessDeniedException</code>, and <code>GetChangeSet</code> returns only metadata, and the proposal's title has no node names or edge endpoints. The service returns <code>accessControl</code> on every proposal.</p> <p>Valid values:</p> <ul> <li> <p> <code>ACL_RESTRICTED</code> - Only an allowed end user can read the content (its operations), and the change set can't be edited. Every caller can read its metadata, and its proposal's <code>title</code> names no nodes or edges.</p> </li> <li> <p> <code>NO_ACL</code> - Every caller can read the content.</p> </li> </ul>"""
    agent_context_id: (
        "capo_context.types.agent_context_identifier.AgentContextIdentifier"
    )
    """<p>The agent context's ID.</p>"""
    expires_at: NotRequired["datetime.datetime"]
    """<p>The date and time when the review window closes, which is when a holding policy's <code>autoRejectAfterSeconds</code> elapses. If no curator has decided the proposal by then, AWS Context rejects it with <code>statusReasonCode</code> <code>REQUEST_EXPIRED</code>. Present only while <code>status</code> is <code>PENDING_REVIEW</code> and a holding policy set a window. Absent on every other status.</p>"""
    created_at: "datetime.datetime"
    """<p>The date and time when the curation proposal was created.</p>"""
    updated_at: "datetime.datetime"
    """<p>The date and time when the curation proposal was last updated, such as when its change set was edited or the proposal was decided. Equal to <code>createdAt</code> until the first update.</p>"""
    status_reason: NotRequired["capo_context.types.status_reason.StatusReason"]
    """<p>Why AWS Context closed the proposal. Set on an <code>ARCHIVED</code> proposal. Absent otherwise.</p>"""
    id: "capo_context.types.curation_proposal_id.CurationProposalId"
    """<p>The proposal's opaque instance ID. Requests take it as <code>curationProposalId</code>.</p>"""
    triggering_policies: NotRequired[
        "capo_context.types.triggering_policy_list.TriggeringPolicyList"
    ]
    """<p>The policies that routed this change set to review (the <code>HOLD_FOR_REVIEW</code> entries in the change set's evaluation). Absent if none held it.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: RejectCurationProposalResponse) -> dict:
    out: dict = {}
    out["changeSetId"] = value["change_set_id"]
    if "title" in value:
        out["title"] = value["title"]
    if "generated_by" in value:
        import capo_context.types.activity

        out["generatedBy"] = capo_context.types.activity.serialize_cbor(
            value["generated_by"]
        )
    out["revisionId"] = value["revision_id"]
    import capo_context.types.curation_proposal_status

    out["status"] = capo_context.types.curation_proposal_status.serialize_cbor(
        value["status"]
    )
    if "status_reason_code" in value:
        import capo_context.types.status_reason_code

        out["statusReasonCode"] = capo_context.types.status_reason_code.serialize_cbor(
            value["status_reason_code"]
        )
    if "access_control" in value:
        import capo_context.types.access_control

        out["accessControl"] = capo_context.types.access_control.serialize_cbor(
            value["access_control"]
        )
    out["agentContextId"] = value["agent_context_id"]
    if "expires_at" in value:
        import capo_context.types._prelude.timestamp

        out["expiresAt"] = capo_context.types._prelude.timestamp.serialize_cbor(
            value["expires_at"]
        )
    import capo_context.types._prelude.timestamp

    out["createdAt"] = capo_context.types._prelude.timestamp.serialize_cbor(
        value["created_at"]
    )
    import capo_context.types._prelude.timestamp

    out["updatedAt"] = capo_context.types._prelude.timestamp.serialize_cbor(
        value["updated_at"]
    )
    if "status_reason" in value:
        import capo_context.types.status_reason

        out["statusReason"] = capo_context.types.status_reason.serialize_cbor(
            value["status_reason"]
        )
    out["id"] = value["id"]
    if "triggering_policies" in value:
        import capo_context.types.triggering_policy_list

        out["triggeringPolicies"] = (
            capo_context.types.triggering_policy_list.serialize_cbor(
                value["triggering_policies"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> RejectCurationProposalResponse:
    out: RejectCurationProposalResponse = {}  # type: ignore[typeddict-item]
    if data.get("changeSetId") is not None:
        out["change_set_id"] = data["changeSetId"]
    else:
        out["change_set_id"] = ""
    if data.get("title") is not None:
        out["title"] = data["title"]
    if data.get("generatedBy") is not None:
        import capo_context.types.activity

        out["generated_by"] = capo_context.types.activity.deserialize_cbor(
            data["generatedBy"]
        )
    if data.get("revisionId") is not None:
        out["revision_id"] = data["revisionId"]
    else:
        out["revision_id"] = ""
    if data.get("status") is not None:
        import capo_context.types.curation_proposal_status

        out["status"] = capo_context.types.curation_proposal_status.deserialize_cbor(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_context.types.curation_proposal_status.CurationProposalStatus", ""
        )
    if data.get("statusReasonCode") is not None:
        import capo_context.types.status_reason_code

        out["status_reason_code"] = (
            capo_context.types.status_reason_code.deserialize_cbor(
                data["statusReasonCode"]
            )
        )
    if data.get("accessControl") is not None:
        import capo_context.types.access_control

        out["access_control"] = capo_context.types.access_control.deserialize_cbor(
            data["accessControl"]
        )
    if data.get("agentContextId") is not None:
        out["agent_context_id"] = data["agentContextId"]
    else:
        out["agent_context_id"] = ""
    if data.get("expiresAt") is not None:
        import capo_context.types._prelude.timestamp

        out["expires_at"] = capo_context.types._prelude.timestamp.deserialize_cbor(
            data["expiresAt"]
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
    if data.get("statusReason") is not None:
        import capo_context.types.status_reason

        out["status_reason"] = capo_context.types.status_reason.deserialize_cbor(
            data["statusReason"]
        )
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("triggeringPolicies") is not None:
        import capo_context.types.triggering_policy_list

        out["triggering_policies"] = (
            capo_context.types.triggering_policy_list.deserialize_cbor(
                data["triggeringPolicies"]
            )
        )
    return out
