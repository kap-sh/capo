"""Generated from Smithy shape ``com.amazonaws.devopsguru#ListAnomaliesForInsightFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.service_collection


class ListAnomaliesForInsightFilters(TypedDict, closed=True):
    service_collection: NotRequired[
        "capo_devops_guru.types.service_collection.ServiceCollection"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: ListAnomaliesForInsightFilters) -> dict:
    out: dict = {}
    if "service_collection" in value:
        import capo_devops_guru.types.service_collection

        out["ServiceCollection"] = (
            capo_devops_guru.types.service_collection._serialize_json(
                value["service_collection"]
            )
        )
    return out
