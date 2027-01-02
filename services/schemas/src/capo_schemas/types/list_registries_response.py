"""Generated from Smithy shape ``com.amazonaws.schemas#ListRegistriesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_schemas.types.__list_of_registry_summary
    import capo_schemas.types.__string


class ListRegistriesResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_schemas.types.__string.__string"]
    """<p>The token that specifies the next page of results to return. To request the first page, leave NextToken empty. The token will expire in 24 hours, and cannot be shared with other accounts.</p>"""
    registries: NotRequired[
        "capo_schemas.types.__list_of_registry_summary.__listOfRegistrySummary"
    ]
    """<p>An array of registry summaries.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRegistriesResponse:
    out: ListRegistriesResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Registries") is not None:
        import capo_schemas.types.__list_of_registry_summary

        out["registries"] = (
            capo_schemas.types.__list_of_registry_summary._deserialize_json(
                data["Registries"]
            )
        )
    return out
