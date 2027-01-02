"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#CatalogOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.boolean
    import capo_elasticsearch_service.types.catalog_configuration


class CatalogOptions(TypedDict, closed=True):
    enabled: "capo_elasticsearch_service.types.boolean.Boolean"
    """<p>Whether the domain publishes data to the catalog. Accepted values true or false</p>"""
    catalog: NotRequired[
        "capo_elasticsearch_service.types.catalog_configuration.CatalogConfiguration"
    ]
    """<p>The catalog that the domain publishes to.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CatalogOptions) -> dict:
    out: dict = {}
    out["Enabled"] = value["enabled"]
    if "catalog" in value:
        import capo_elasticsearch_service.types.catalog_configuration

        out["Catalog"] = (
            capo_elasticsearch_service.types.catalog_configuration._serialize_json(
                value["catalog"]
            )
        )
    return out


def _deserialize_json(data: dict) -> CatalogOptions:
    out: CatalogOptions = {}  # type: ignore[typeddict-item]
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    else:
        out["enabled"] = False
    if data.get("Catalog") is not None:
        import capo_elasticsearch_service.types.catalog_configuration

        out["catalog"] = (
            capo_elasticsearch_service.types.catalog_configuration._deserialize_json(
                data["Catalog"]
            )
        )
    return out
