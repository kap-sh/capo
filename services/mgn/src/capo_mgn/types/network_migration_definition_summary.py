"""Generated from Smithy shape ``com.amazonaws.mgn#NetworkMigrationDefinitionSummary``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.arn
    import capo_mgn.types.definition_type
    import capo_mgn.types.network_migration_definition_id
    import capo_mgn.types.network_migration_definition_name
    import capo_mgn.types.scope_tags_map
    import capo_mgn.types.source_environment
    import capo_mgn.types.tags_map


class NetworkMigrationDefinitionSummary(TypedDict, closed=True):
    network_migration_definition_id: NotRequired[
        "capo_mgn.types.network_migration_definition_id.NetworkMigrationDefinitionID"
    ]
    """<p>The unique identifier of the network migration definition.</p>"""
    name: NotRequired[
        "capo_mgn.types.network_migration_definition_name.NetworkMigrationDefinitionName"
    ]
    """<p>The name of the network migration definition.</p>"""
    source_environment: NotRequired[
        "capo_mgn.types.source_environment.SourceEnvironment"
    ]
    """<p>The source environment configuration.</p>"""
    arn: NotRequired["capo_mgn.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) of the network migration definition.</p>"""
    tags: NotRequired["capo_mgn.types.tags_map.TagsMap"]
    """<p>Tags assigned to the network migration definition.</p>"""
    scope_tags: NotRequired["capo_mgn.types.scope_tags_map.ScopeTagsMap"]
    """<p>Scope tags for the network migration definition.</p>"""
    definition_type: NotRequired["capo_mgn.types.definition_type.DefinitionType"]
    """<p>The type of the network migration definition.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NetworkMigrationDefinitionSummary:
    out: NetworkMigrationDefinitionSummary = {}  # type: ignore[typeddict-item]
    if data.get("networkMigrationDefinitionID") is not None:
        out["network_migration_definition_id"] = data["networkMigrationDefinitionID"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("sourceEnvironment") is not None:
        out["source_environment"] = data["sourceEnvironment"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("tags") is not None:
        import capo_mgn.types.tags_map

        out["tags"] = capo_mgn.types.tags_map._deserialize_json(data["tags"])
    if data.get("scopeTags") is not None:
        import capo_mgn.types.scope_tags_map

        out["scope_tags"] = capo_mgn.types.scope_tags_map._deserialize_json(
            data["scopeTags"]
        )
    if data.get("definitionType") is not None:
        out["definition_type"] = data["definitionType"]
    return out


def _redact_sensitive(value: NetworkMigrationDefinitionSummary) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tags" in value:
        out["tags"] = "*** Sensitive Data Redacted ***"
    if "scope_tags" in value:
        out["scope_tags"] = "*** Sensitive Data Redacted ***"
    return out
