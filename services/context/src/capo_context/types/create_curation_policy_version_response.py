"""Generated from Smithy shape ``com.amazonaws.context#CreateCurationPolicyVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_context.types.auto_reject_after_seconds
    import capo_context.types.curation_policy_arn_string
    import capo_context.types.curation_policy_id
    import capo_context.types.curation_policy_revision
    import capo_context.types.curation_policy_status
    import capo_context.types.curation_policy_version_string
    import capo_context.types.policy_text
    import capo_context.types.resource_name
    import capo_context.types.user_defined_string


class CreateCurationPolicyVersionResponse(TypedDict, closed=True):
    id: "capo_context.types.curation_policy_id.CurationPolicyId"
    """<p>The ID of the curation policy. Requests take it as <code>curationPolicyId</code>.</p>"""
    arn: "capo_context.types.curation_policy_arn_string.CurationPolicyArnString"
    """<p>The ARN of the curation policy.</p>"""
    name: "capo_context.types.resource_name.ResourceName"
    """<p>The name of the curation policy.</p>"""
    last_published_version: NotRequired[
        "capo_context.types.curation_policy_version_string.CurationPolicyVersionString"
    ]
    """<p>Newest published version. Absent until the policy's first version is created (a DRAFT that has never been published has no version).</p>"""
    revision_id: "capo_context.types.curation_policy_revision.CurationPolicyRevision"
    """<p>An opaque revision token for the working copy. Pass it as <code>revisionId</code> on <code>UpdateCurationPolicy</code>. The update applies only if the token still matches the current working copy.</p>"""
    created_at: "datetime.datetime"
    """<p>The date and time when the curation policy was created.</p>"""
    updated_at: "datetime.datetime"
    """<p>When the resource last changed. Equal to <code>createdAt</code> until the first update.</p>"""
    auto_reject_after_seconds: NotRequired[
        "capo_context.types.auto_reject_after_seconds.AutoRejectAfterSeconds"
    ]
    """<p>The number of seconds that a proposal held for review under this policy can wait for a decision before AWS Context rejects it with <code>statusReasonCode</code> <code>REQUEST_EXPIRED</code>. From 86,400 seconds (1 day) to 15,552,000 seconds (180 days). Absent if proposals held under this policy are never rejected automatically.</p>"""
    description: NotRequired["capo_context.types.user_defined_string.UserDefinedString"]
    """<p>The description of the curation policy.</p>"""
    policy_document: "capo_context.types.policy_text.PolicyText"
    """<p>The policy's rules, as a Cedar policy document: the rule the engine evaluates. Always present on the resource.</p>"""
    status: "capo_context.types.curation_policy_status.CurationPolicyStatus"
    """<p>The policy's status.</p> <p>Valid values:</p> <ul> <li> <p> <code>DRAFT</code> - The policy has never been published, so no agent context enforces it.</p> </li> <li> <p> <code>ACTIVE</code> - The policy has a published version, which the agent contexts associated with it enforce.</p> </li> <li> <p> <code>DELETED</code> - The policy is deleted. Nothing enforces it, and only GetCurationPolicy still returns it.</p> </li> </ul>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreateCurationPolicyVersionResponse) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    out["arn"] = value["arn"]
    out["name"] = value["name"]
    if "last_published_version" in value:
        out["lastPublishedVersion"] = value["last_published_version"]
    out["revisionId"] = value["revision_id"]
    import capo_context.types._prelude.timestamp

    out["createdAt"] = capo_context.types._prelude.timestamp.serialize_cbor(
        value["created_at"]
    )
    import capo_context.types._prelude.timestamp

    out["updatedAt"] = capo_context.types._prelude.timestamp.serialize_cbor(
        value["updated_at"]
    )
    if "auto_reject_after_seconds" in value:
        out["autoRejectAfterSeconds"] = value["auto_reject_after_seconds"]
    if "description" in value:
        out["description"] = value["description"]
    out["policyDocument"] = value["policy_document"]
    import capo_context.types.curation_policy_status

    out["status"] = capo_context.types.curation_policy_status.serialize_cbor(
        value["status"]
    )
    return out


def deserialize_cbor(data: dict) -> CreateCurationPolicyVersionResponse:
    out: CreateCurationPolicyVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("lastPublishedVersion") is not None:
        out["last_published_version"] = data["lastPublishedVersion"]
    if data.get("revisionId") is not None:
        out["revision_id"] = data["revisionId"]
    else:
        out["revision_id"] = ""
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
    if data.get("autoRejectAfterSeconds") is not None:
        out["auto_reject_after_seconds"] = data["autoRejectAfterSeconds"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("policyDocument") is not None:
        out["policy_document"] = data["policyDocument"]
    else:
        out["policy_document"] = ""
    if data.get("status") is not None:
        import capo_context.types.curation_policy_status

        out["status"] = capo_context.types.curation_policy_status.deserialize_cbor(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_context.types.curation_policy_status.CurationPolicyStatus", ""
        )
    return out
