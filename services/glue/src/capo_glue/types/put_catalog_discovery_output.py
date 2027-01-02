"""Generated from Smithy shape ``com.amazonaws.glue#PutCatalogDiscoveryOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.catalog_discovery_errors
    import capo_glue.types.catalog_discovery_mode


class PutCatalogDiscoveryOutput(TypedDict, closed=True):
    mode: NotRequired["capo_glue.types.catalog_discovery_mode.CatalogDiscoveryMode"]
    """<p>The catalog discovery mode that is set.</p>"""
    errors: NotRequired[
        "capo_glue.types.catalog_discovery_errors.CatalogDiscoveryErrors"
    ]
    """<p>The problems that occurred while Glue set up the change and that you can fix, such as a missing permission. The mode is still set. After you fix a problem, call <code>PutCatalogDiscovery</code> again with the same mode to run the setup again. The list is empty when nothing failed.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutCatalogDiscoveryOutput:
    out: PutCatalogDiscoveryOutput = {}  # type: ignore[typeddict-item]
    if data.get("Mode") is not None:
        import capo_glue.types.catalog_discovery_mode

        out["mode"] = capo_glue.types.catalog_discovery_mode._deserialize_aws_json_1_1(
            data["Mode"]
        )
    if data.get("Errors") is not None:
        import capo_glue.types.catalog_discovery_errors

        out["errors"] = (
            capo_glue.types.catalog_discovery_errors._deserialize_aws_json_1_1(
                data["Errors"]
            )
        )
    return out
