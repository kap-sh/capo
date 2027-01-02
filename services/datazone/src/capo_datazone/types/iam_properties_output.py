"""Generated from Smithy shape ``com.amazonaws.datazone#IamPropertiesOutput``."""

from typing_extensions import NotRequired, TypedDict


class IamPropertiesOutput(TypedDict, closed=True):
    environment_id: NotRequired["str"]
    """<p>The environment ID of the connection.</p>"""
    glue_lineage_sync_enabled: NotRequired["bool"]
    """<p>Specifies whether Amazon Web Services Glue lineage sync is enabled for a connection.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IamPropertiesOutput:
    out: IamPropertiesOutput = {}  # type: ignore[typeddict-item]
    if data.get("environmentId") is not None:
        out["environment_id"] = data["environmentId"]
    if data.get("glueLineageSyncEnabled") is not None:
        out["glue_lineage_sync_enabled"] = data["glueLineageSyncEnabled"]
    return out
