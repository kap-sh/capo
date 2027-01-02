"""Generated from Smithy shape ``com.amazonaws.datazone#LakehousePropertiesPatch``."""

from typing_extensions import NotRequired, TypedDict


class LakehousePropertiesPatch(TypedDict, closed=True):
    glue_lineage_sync_enabled: NotRequired["bool"]
    """<p>Specifies whether to enable Glue lineage sync for tables managed by Glue crawlers.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LakehousePropertiesPatch) -> dict:
    out: dict = {}
    if "glue_lineage_sync_enabled" in value:
        out["glueLineageSyncEnabled"] = value["glue_lineage_sync_enabled"]
    return out
