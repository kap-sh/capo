"""Generated from Smithy shape ``com.amazonaws.apiportal#AssociateManagedApisResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.failed_managed_api_item_list


class AssociateManagedApisResponse(TypedDict, closed=True):
    failed_items: (
        "capo_apiportal.types.failed_managed_api_item_list.FailedManagedApiItemList"
    )
    """The Managed APIs that could not be processed. IDs not listed here succeeded."""


# --- restJson1 ser/de ---
def serialize_json(value: AssociateManagedApisResponse) -> dict:
    out: dict = {}
    import capo_apiportal.types.failed_managed_api_item_list

    out["failedItems"] = (
        capo_apiportal.types.failed_managed_api_item_list.serialize_json(
            value["failed_items"]
        )
    )
    return out


def deserialize_json(data: dict) -> AssociateManagedApisResponse:
    out: AssociateManagedApisResponse = {}  # type: ignore[typeddict-item]
    if data.get("failedItems") is not None:
        import capo_apiportal.types.failed_managed_api_item_list

        out["failed_items"] = (
            capo_apiportal.types.failed_managed_api_item_list.deserialize_json(
                data["failedItems"]
            )
        )
    else:
        out["failed_items"] = []
    return out
