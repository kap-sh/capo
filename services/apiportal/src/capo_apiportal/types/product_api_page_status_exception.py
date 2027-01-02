"""Generated from Smithy shape ``com.amazonaws.apiportal#ProductApiPageStatusException``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.message
    import capo_apiportal.types.product_api_page_status_exception_type


class ProductApiPageStatusException(TypedDict, closed=True):
    exception: NotRequired[
        "capo_apiportal.types.product_api_page_status_exception_type.ProductApiPageStatusExceptionType"
    ]
    message: NotRequired["capo_apiportal.types.message.Message"]
    """A description of the failure."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProductApiPageStatusException:
    out: ProductApiPageStatusException = {}  # type: ignore[typeddict-item]
    if data.get("exception") is not None:
        import capo_apiportal.types.product_api_page_status_exception_type

        out["exception"] = (
            capo_apiportal.types.product_api_page_status_exception_type._deserialize_json(
                data["exception"]
            )
        )
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
