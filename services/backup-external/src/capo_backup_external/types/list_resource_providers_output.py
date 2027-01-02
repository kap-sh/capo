"""Generated from Smithy shape ``com.amazonaws.backupexternal#ListResourceProvidersOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.resource_provider_list


class ListResourceProvidersOutput(TypedDict, closed=True):
    next_token: NotRequired["str"]
    """The token to use to retrieve the next page of results. If there are no additional results, this value is not returned."""
    items: "capo_backup_external.types.resource_provider_list.ResourceProviderList"
    """The list of resource provider summaries."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListResourceProvidersOutput:
    out: ListResourceProvidersOutput = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Items") is not None:
        import capo_backup_external.types.resource_provider_list

        out["items"] = (
            capo_backup_external.types.resource_provider_list._deserialize_json(
                data["Items"]
            )
        )
    else:
        out["items"] = []
    return out
