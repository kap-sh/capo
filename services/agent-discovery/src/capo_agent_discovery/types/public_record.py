"""Generated from Smithy shape ``com.amazonaws.agentdiscovery#PublicRecord``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_agent_discovery.types.description
    import capo_agent_discovery.types.descriptor_map
    import capo_agent_discovery.types.display_name
    import capo_agent_discovery.types.domain_name
    import capo_agent_discovery.types.identifier
    import capo_agent_discovery.types.record_type
    import capo_agent_discovery.types.record_version
    import capo_agent_discovery.types.trust_manifest_list


class PublicRecord(TypedDict, closed=True):
    identifier: "capo_agent_discovery.types.identifier.Identifier"
    display_name: "capo_agent_discovery.types.display_name.displayName"
    """The record's display name."""
    description: NotRequired["capo_agent_discovery.types.description.description"]
    """A description of the record."""
    record_type: "capo_agent_discovery.types.record_type.RecordType"
    """The kind of resource the record describes, such as an agent, a tool, or a skill."""
    domain: NotRequired["capo_agent_discovery.types.domain_name.DomainName"]
    descriptors: NotRequired["capo_agent_discovery.types.descriptor_map.DescriptorMap"]
    """Every PUBLIC descriptor slot the record was published with, as published: each slot's `source`, inline `data`, `version` and nested `additionalData`, the `custom` slot included. Absent on a record discovered at a partner source; ARD serves the partner's cards."""
    trust_manifests: NotRequired[
        "capo_agent_discovery.types.trust_manifest_list.TrustManifestList"
    ]
    """Trust Manifests (AI Catalog Trust Manifest Object), today only the registry's own, `contributor` `did:web:agent-registry.global.api.aws`. Its one provenance link says how the registry got the record: `relation` is `publishedFrom` for a record its owner published and `discoveredFrom` for one the registry discovered at a partner source, with `sourceId` as `ProvenanceLink.sourceId` describes. The `provenance` filter takes the same values (see `ProvenanceRelation`). It's left off when the registry can't name the source: a `federatedFrom` record until the index carries the peer registry, a discovered record with no source, or a missing or unknown origin. The manifest is unsigned, so it attributes the claim to the registry and doesn't authenticate it."""
    record_version: NotRequired[
        "capo_agent_discovery.types.record_version.recordVersion"
    ]
    """The record's version string, set by its publisher. Left off when the record has none, for example a discovered record whose source carries no version."""
    created_at: NotRequired["datetime.datetime"]
    """When the record was created."""
    updated_at: NotRequired["datetime.datetime"]
    """When the record was last updated."""


# --- restJson1 ser/de ---
def serialize_json(value: PublicRecord) -> dict:
    out: dict = {}
    import capo_agent_discovery.types.identifier

    out["identifier"] = capo_agent_discovery.types.identifier.serialize_json(
        value["identifier"]
    )
    out["displayName"] = value["display_name"]
    if "description" in value:
        out["description"] = value["description"]
    import capo_agent_discovery.types.record_type

    out["recordType"] = capo_agent_discovery.types.record_type.serialize_json(
        value["record_type"]
    )
    if "domain" in value:
        out["domain"] = value["domain"]
    if "descriptors" in value:
        import capo_agent_discovery.types.descriptor_map

        out["descriptors"] = capo_agent_discovery.types.descriptor_map.serialize_json(
            value["descriptors"]
        )
    if "trust_manifests" in value:
        import capo_agent_discovery.types.trust_manifest_list

        out["trustManifests"] = (
            capo_agent_discovery.types.trust_manifest_list.serialize_json(
                value["trust_manifests"]
            )
        )
    if "record_version" in value:
        out["recordVersion"] = value["record_version"]
    if "created_at" in value:
        import capo_agent_discovery.types._prelude.timestamp

        out["createdAt"] = capo_agent_discovery.types._prelude.timestamp.serialize_json(
            value["created_at"]
        )
    if "updated_at" in value:
        import capo_agent_discovery.types._prelude.timestamp

        out["updatedAt"] = capo_agent_discovery.types._prelude.timestamp.serialize_json(
            value["updated_at"]
        )
    return out


def deserialize_json(data: dict) -> PublicRecord:
    out: PublicRecord = {}  # type: ignore[typeddict-item]
    if data.get("identifier") is not None:
        import capo_agent_discovery.types.identifier

        out["identifier"] = capo_agent_discovery.types.identifier.deserialize_json(
            data["identifier"]
        )
    else:
        out["identifier"] = {"$unknown": {"name": ""}}
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    else:
        out["display_name"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("recordType") is not None:
        import capo_agent_discovery.types.record_type

        out["record_type"] = capo_agent_discovery.types.record_type.deserialize_json(
            data["recordType"]
        )
    else:
        import typing

        out["record_type"] = typing.cast(
            "capo_agent_discovery.types.record_type.RecordType", ""
        )
    if data.get("domain") is not None:
        out["domain"] = data["domain"]
    if data.get("descriptors") is not None:
        import capo_agent_discovery.types.descriptor_map

        out["descriptors"] = capo_agent_discovery.types.descriptor_map.deserialize_json(
            data["descriptors"]
        )
    if data.get("trustManifests") is not None:
        import capo_agent_discovery.types.trust_manifest_list

        out["trust_manifests"] = (
            capo_agent_discovery.types.trust_manifest_list.deserialize_json(
                data["trustManifests"]
            )
        )
    if data.get("recordVersion") is not None:
        out["record_version"] = data["recordVersion"]
    if data.get("createdAt") is not None:
        import capo_agent_discovery.types._prelude.timestamp

        out["created_at"] = (
            capo_agent_discovery.types._prelude.timestamp.deserialize_json(
                data["createdAt"]
            )
        )
    if data.get("updatedAt") is not None:
        import capo_agent_discovery.types._prelude.timestamp

        out["updated_at"] = (
            capo_agent_discovery.types._prelude.timestamp.deserialize_json(
                data["updatedAt"]
            )
        )
    return out
