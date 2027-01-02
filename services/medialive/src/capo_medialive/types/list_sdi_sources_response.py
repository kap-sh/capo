"""Generated from Smithy shape ``com.amazonaws.medialive#ListSdiSourcesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_sdi_source_summary
    import capo_medialive.types.__string


class ListSdiSourcesResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_medialive.types.__string.__string"]
    sdi_sources: NotRequired[
        "capo_medialive.types.__list_of_sdi_source_summary.__listOfSdiSourceSummary"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSdiSourcesResponse:
    out: ListSdiSourcesResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("sdiSources") is not None:
        import capo_medialive.types.__list_of_sdi_source_summary

        out["sdi_sources"] = (
            capo_medialive.types.__list_of_sdi_source_summary._deserialize_json(
                data["sdiSources"]
            )
        )
    return out
