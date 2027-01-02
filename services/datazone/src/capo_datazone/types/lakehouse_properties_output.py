"""Generated from Smithy shape ``com.amazonaws.datazone#LakehousePropertiesOutput``."""

from typing_extensions import NotRequired, TypedDict


class LakehousePropertiesOutput(TypedDict, closed=True):
    glue_lineage_sync_enabled: NotRequired["bool"]
    """<p>Specifies whether Glue lineage sync is enabled for tables managed by Glue crawlers.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LakehousePropertiesOutput:
    out: LakehousePropertiesOutput = {}  # type: ignore[typeddict-item]
    if data.get("glueLineageSyncEnabled") is not None:
        out["glue_lineage_sync_enabled"] = data["glueLineageSyncEnabled"]
    return out
