"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#CatalogOptionsStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.catalog_options
    import capo_elasticsearch_service.types.option_status


class CatalogOptionsStatus(TypedDict, closed=True):
    options: NotRequired[
        "capo_elasticsearch_service.types.catalog_options.CatalogOptions"
    ]
    """<p>The catalog options configured for the domain.</p>"""
    status: NotRequired["capo_elasticsearch_service.types.option_status.OptionStatus"]
    """<p>The status of the catalog options for the domain.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CatalogOptionsStatus:
    out: CatalogOptionsStatus = {}  # type: ignore[typeddict-item]
    if data.get("Options") is not None:
        import capo_elasticsearch_service.types.catalog_options

        out["options"] = (
            capo_elasticsearch_service.types.catalog_options._deserialize_json(
                data["Options"]
            )
        )
    if data.get("Status") is not None:
        import capo_elasticsearch_service.types.option_status

        out["status"] = (
            capo_elasticsearch_service.types.option_status._deserialize_json(
                data["Status"]
            )
        )
    return out
