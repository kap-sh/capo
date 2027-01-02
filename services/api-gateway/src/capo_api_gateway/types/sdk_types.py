"""Generated from Smithy shape ``com.amazonaws.apigateway#SdkTypes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.list_of_sdk_type


class SdkTypes(TypedDict, closed=True):
    items: NotRequired["capo_api_gateway.types.list_of_sdk_type.ListOfSdkType"]
    """<p>The current page of elements from this collection.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SdkTypes:
    out: SdkTypes = {}  # type: ignore[typeddict-item]
    if data.get("item") is not None:
        import capo_api_gateway.types.list_of_sdk_type

        out["items"] = capo_api_gateway.types.list_of_sdk_type._deserialize_json(
            data["item"]
        )
    return out
