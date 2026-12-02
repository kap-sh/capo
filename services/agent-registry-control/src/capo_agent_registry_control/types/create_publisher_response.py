"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#CreatePublisherResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_agent_registry_control.types.domain_challenge
    import capo_agent_registry_control.types.identifier
    import capo_agent_registry_control.types.identifier_type
    import capo_agent_registry_control.types.publisher_identifier_arn
    import capo_agent_registry_control.types.status_reason
    import capo_agent_registry_control.types.tag_map
    import capo_agent_registry_control.types.verification_status


class CreatePublisherResponse(TypedDict, closed=True):
    value: "capo_agent_registry_control.types.identifier.Identifier"
    """<p>The domain that the publisher represents.</p>"""
    identifier_type: "capo_agent_registry_control.types.identifier_type.IdentifierType"
    """<p>The type of the publisher's identifier. <code>DOMAIN</code> is the only supported value.</p>"""
    status: "capo_agent_registry_control.types.verification_status.VerificationStatus"
    """<p>The domain verification status of the publisher. A newly created publisher is <code>ACTION_REQUIRED</code>. A retry with the original <code>clientToken</code> returns the publisher's current status.</p>"""
    status_reason: NotRequired[
        "capo_agent_registry_control.types.status_reason.StatusReason"
    ]
    """<p>The reason for the publisher's current status. Present only when a reason is available.</p>"""
    domain_challenge: NotRequired[
        "capo_agent_registry_control.types.domain_challenge.DomainChallenge"
    ]
    """<p>The Domain Name System (DNS) TXT record to create to prove that you control the publisher's domain. While the publisher is <code>ACTION_REQUIRED</code>, create a TXT record with this <code>recordName</code> and <code>recordValue</code>. After the registry finds the record, the publisher becomes <code>ACTIVE</code>. You can then associate registry records with it by calling <code>AssociatePublisher</code>.</p>"""
    tags: NotRequired["capo_agent_registry_control.types.tag_map.TagMap"]
    """<p>The tags attached to the publisher.</p>"""
    created_at: "datetime.datetime"
    """<p>The date and time that the publisher was created.</p>"""
    updated_at: "datetime.datetime"
    """<p>The date and time that the publisher was last updated.</p>"""
    publisher_arn: "capo_agent_registry_control.types.publisher_identifier_arn.PublisherIdentifierArn"
    """<p>The Amazon Resource Name (ARN) of the publisher.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreatePublisherResponse) -> dict:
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
    if "status_reason" in value:
        out["statusReason"] = value["status_reason"]
    if "domain_challenge" in value:
        import capo_agent_registry_control.types.domain_challenge

        out["domainChallenge"] = (
            capo_agent_registry_control.types.domain_challenge.serialize_json(
                value["domain_challenge"]
            )
        )
    if "tags" in value:
        import capo_agent_registry_control.types.tag_map

        out["tags"] = capo_agent_registry_control.types.tag_map.serialize_json(
            value["tags"]
        )
    import capo_agent_registry_control.types._prelude.timestamp

    out["createdAt"] = (
        capo_agent_registry_control.types._prelude.timestamp.serialize_json(
            value["created_at"]
        )
    )
    import capo_agent_registry_control.types._prelude.timestamp

    out["updatedAt"] = (
        capo_agent_registry_control.types._prelude.timestamp.serialize_json(
            value["updated_at"]
        )
    )
    out["publisherArn"] = value["publisher_arn"]
    return out


def deserialize_json(data: dict) -> CreatePublisherResponse:
    out: CreatePublisherResponse = {}  # type: ignore[typeddict-item]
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
    if data.get("statusReason") is not None:
        out["status_reason"] = data["statusReason"]
    if data.get("domainChallenge") is not None:
        import capo_agent_registry_control.types.domain_challenge

        out["domain_challenge"] = (
            capo_agent_registry_control.types.domain_challenge.deserialize_json(
                data["domainChallenge"]
            )
        )
    if data.get("tags") is not None:
        import capo_agent_registry_control.types.tag_map

        out["tags"] = capo_agent_registry_control.types.tag_map.deserialize_json(
            data["tags"]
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
    if data.get("updatedAt") is not None:
        import capo_agent_registry_control.types._prelude.timestamp

        out["updated_at"] = (
            capo_agent_registry_control.types._prelude.timestamp.deserialize_json(
                data["updatedAt"]
            )
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("publisherArn") is not None:
        out["publisher_arn"] = data["publisherArn"]
    else:
        out["publisher_arn"] = ""
    return out


def redact_sensitive(value: CreatePublisherResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "status_reason" in value:
        out["status_reason"] = "*** Sensitive Data Redacted ***"
    return out
