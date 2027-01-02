"""Generated from Smithy shape ``com.amazonaws.securityhub#OcsfFindingsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.ocsf_finding

OcsfFindingsList: TypeAlias = list["capo_securityhub.types.ocsf_finding.OcsfFinding"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> OcsfFindingsList:
    return [item for item in data if item is not None]
