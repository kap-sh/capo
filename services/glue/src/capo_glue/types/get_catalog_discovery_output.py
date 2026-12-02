"""Generated from Smithy shape ``com.amazonaws.glue#GetCatalogDiscoveryOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.catalog_discovery_errors
    import capo_glue.types.catalog_discovery_mode


class GetCatalogDiscoveryOutput(TypedDict, closed=True):
    mode: NotRequired["capo_glue.types.catalog_discovery_mode.CatalogDiscoveryMode"]
    """<p>Whether business context and search is turned on for the Data Catalog. Valid values are <code>OPTED_IN</code> and <code>OPTED_OUT</code>.</p>"""
    errors: NotRequired[
        "capo_glue.types.catalog_discovery_errors.CatalogDiscoveryErrors"
    ]
    """<p>The problems with the last change to the catalog discovery mode. This includes the work that Glue runs in the background after the change. The list is empty when nothing failed.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GetCatalogDiscoveryOutput) -> dict:
    out: dict = {}
    if "mode" in value:
        import capo_glue.types.catalog_discovery_mode

        out["Mode"] = capo_glue.types.catalog_discovery_mode.serialize_aws_json_1_1(
            value["mode"]
        )
    if "errors" in value:
        import capo_glue.types.catalog_discovery_errors

        out["Errors"] = capo_glue.types.catalog_discovery_errors.serialize_aws_json_1_1(
            value["errors"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> GetCatalogDiscoveryOutput:
    out: GetCatalogDiscoveryOutput = {}  # type: ignore[typeddict-item]
    if data.get("Mode") is not None:
        import capo_glue.types.catalog_discovery_mode

        out["mode"] = capo_glue.types.catalog_discovery_mode.deserialize_aws_json_1_1(
            data["Mode"]
        )
    if data.get("Errors") is not None:
        import capo_glue.types.catalog_discovery_errors

        out["errors"] = (
            capo_glue.types.catalog_discovery_errors.deserialize_aws_json_1_1(
                data["Errors"]
            )
        )
    return out
