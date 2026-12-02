"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#PublisherSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_agent_registry_control.types.identifier
    import capo_agent_registry_control.types.identifier_type
    import capo_agent_registry_control.types.publisher_identifier_arn
    import capo_agent_registry_control.types.verification_status


class PublisherSummary(TypedDict, closed=True):
    value: "capo_agent_registry_control.types.identifier.Identifier"
    """<p>The domain that the publisher represents.</p>"""
    identifier_type: "capo_agent_registry_control.types.identifier_type.IdentifierType"
    """<p>The type of the publisher's identifier. <code>DOMAIN</code> is the only supported value.</p>"""
    status: "capo_agent_registry_control.types.verification_status.VerificationStatus"
    """<p>The domain verification status of the publisher. Only an <code>ACTIVE</code> publisher accepts new registry record associations. The status is one of the following:</p> <ul> <li> <p> <code>ACTION_REQUIRED</code> - The registry is waiting to find the Domain Name System (DNS) TXT record described by the publisher's <code>domainChallenge</code>, which <code>GetPublisher</code> returns.</p> </li> <li> <p> <code>ACTIVE</code> - The domain is verified. You can associate registry records with the publisher.</p> </li> <li> <p> <code>SUSPENDED</code> - The domain was verified, but a later check found the TXT record missing or changed. The publisher returns to <code>ACTIVE</code> when the record is found again, and becomes <code>FAILED</code> if the record stays missing. If you can't restore the record, call <code>ValidatePublisher</code> to restart verification with a new challenge.</p> </li> <li> <p> <code>FAILED</code> - Verification didn't succeed, for example because the TXT record wasn't found in time or another account verified the domain first. Call <code>ValidatePublisher</code> to try again.</p> </li> <li> <p> <code>DELETING</code> - A delete is in progress. You can't associate registry records with the publisher.</p> </li> </ul>"""
    created_at: "datetime.datetime"
    """<p>The date and time that the publisher was created.</p>"""
    publisher_arn: "capo_agent_registry_control.types.publisher_identifier_arn.PublisherIdentifierArn"
    """<p>The Amazon Resource Name (ARN) of the publisher.</p>"""
    association_count: NotRequired["int"]
    """<p>The number of registry records associated with the publisher, in any association status. Absent when the count isn't available.</p>"""
    pending_association_approval_count: NotRequired["int"]
    """<p>The number of the publisher's associations that are <code>PENDING_APPROVAL</code>. Absent when the count isn't available.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PublisherSummary) -> dict:
    out: dict = {}
    import capo_agent_registry_control.types.identifier

    out["value"] = capo_agent_registry_control.types.identifier.serialize_json(
        value["value"]
    )
    import capo_agent_registry_control.types.identifier_type

    out["identifierType"] = (
        capo_agent_registry_control.types.identifier_type.serialize_json(
            value.get("identifier_type", "DOMAIN")
        )
    )
    import capo_agent_registry_control.types.verification_status

    out["status"] = (
        capo_agent_registry_control.types.verification_status.serialize_json(
            value["status"]
        )
    )
    import capo_agent_registry_control.types._prelude.timestamp

    out["createdAt"] = (
        capo_agent_registry_control.types._prelude.timestamp.serialize_json(
            value["created_at"]
        )
    )
    out["publisherArn"] = value["publisher_arn"]
    if "association_count" in value:
        out["associationCount"] = value["association_count"]
    if "pending_association_approval_count" in value:
        out["pendingAssociationApprovalCount"] = value[
            "pending_association_approval_count"
        ]
    return out


def deserialize_json(data: dict) -> PublisherSummary:
    out: PublisherSummary = {}  # type: ignore[typeddict-item]
    if data.get("value") is not None:
        import capo_agent_registry_control.types.identifier

        out["value"] = capo_agent_registry_control.types.identifier.deserialize_json(
            data["value"]
        )
    else:
        out["value"] = {"$unknown": {"name": ""}}
    if data.get("identifierType") is not None:
        import capo_agent_registry_control.types.identifier_type

        out["identifier_type"] = (
            capo_agent_registry_control.types.identifier_type.deserialize_json(
                data["identifierType"]
            )
        )
    else:
        out["identifier_type"] = "DOMAIN"
    if data.get("status") is not None:
        import capo_agent_registry_control.types.verification_status

        out["status"] = (
            capo_agent_registry_control.types.verification_status.deserialize_json(
                data["status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_agent_registry_control.types.verification_status.VerificationStatus",
            "",
        )
    if data.get("createdAt") is not None:
        import capo_agent_registry_control.types._prelude.timestamp

        out["created_at"] = (
            capo_agent_registry_control.types._prelude.timestamp.deserialize_json(
                data["createdAt"]
            )
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("publisherArn") is not None:
        out["publisher_arn"] = data["publisherArn"]
    else:
        out["publisher_arn"] = ""
    if data.get("associationCount") is not None:
        out["association_count"] = data["associationCount"]
    if data.get("pendingAssociationApprovalCount") is not None:
        out["pending_association_approval_count"] = data[
            "pendingAssociationApprovalCount"
        ]
    return out
