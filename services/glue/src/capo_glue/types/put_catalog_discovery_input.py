"""Generated from Smithy shape ``com.amazonaws.glue#PutCatalogDiscoveryInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.catalog_discovery_mode


class PutCatalogDiscoveryInput(TypedDict, closed=True):
    mode: NotRequired["capo_glue.types.catalog_discovery_mode.CatalogDiscoveryMode"]
    """<p>The catalog discovery mode to set. Valid values are <code>OPTED_IN</code> and <code>OPTED_OUT</code>. This field is required.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PutCatalogDiscoveryInput) -> dict:
    out: dict = {}
    if "mode" in value:
        import capo_glue.types.catalog_discovery_mode

        out["Mode"] = capo_glue.types.catalog_discovery_mode._serialize_aws_json_1_1(
            value["mode"]
        )
    return out
