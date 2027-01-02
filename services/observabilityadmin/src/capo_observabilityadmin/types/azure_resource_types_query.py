"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#AzureResourceTypesQuery``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.azure_query_scope


class AzureResourceTypesQuery(TypedDict, closed=True):
    scope: NotRequired[
        "capo_observabilityadmin.types.azure_query_scope.AzureQueryScope"
    ]
    """<p>Limits the query to a management group or to specific subscriptions.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AzureResourceTypesQuery) -> dict:
    out: dict = {}
    if "scope" in value:
        import capo_observabilityadmin.types.azure_query_scope

        out["Scope"] = capo_observabilityadmin.types.azure_query_scope._serialize_json(
            value["scope"]
        )
    return out
