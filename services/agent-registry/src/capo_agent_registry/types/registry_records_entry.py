"""Generated from Smithy shape ``com.amazonaws.agentregistry#RegistryRecordsEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_agent_registry.types.registry_identifier
    import capo_agent_registry.types.registry_record_id_list


class RegistryRecordsEntry(TypedDict, closed=True):
    registry_id: "capo_agent_registry.types.registry_identifier.RegistryIdentifier"
    """<p> The identifier of the registry to retrieve the records from. You can provide either the full Amazon Resource Name (ARN) or the registry ID.</p>"""
    record_ids: "capo_agent_registry.types.registry_record_id_list.RegistryRecordIdList"
    """<p> The record IDs to retrieve from the registry. You can specify 1 through 100 record IDs.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RegistryRecordsEntry) -> dict:
    out: dict = {}
    out["registryId"] = value["registry_id"]
    import capo_agent_registry.types.registry_record_id_list

    out["recordIds"] = (
        capo_agent_registry.types.registry_record_id_list._serialize_json(
            value["record_ids"]
        )
    )
    return out
