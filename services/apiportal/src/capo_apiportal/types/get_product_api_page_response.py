"""Generated from Smithy shape ``com.amazonaws.apiportal#GetProductApiPageResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_apiportal.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_apiportal.types.api_id
    import capo_apiportal.types.api_page_display_content_response
    import capo_apiportal.types.product_api_page_arn
    import capo_apiportal.types.product_api_page_id
    import capo_apiportal.types.product_api_page_status_exception
    import capo_apiportal.types.status
    import capo_apiportal.types.tags
    import capo_apiportal.types.try_it_state


class GetProductApiPageResponse(TypedDict, closed=True):
    product_api_page_id: "capo_apiportal.types.product_api_page_id.ProductApiPageId"
    """The identifier of the API page."""
    product_api_page_arn: "capo_apiportal.types.product_api_page_arn.ProductApiPageArn"
    """The ARN of the API page."""
    api_id: "capo_apiportal.types.api_id.ApiId"
    """The API the page documents."""
    display_content: "capo_apiportal.types.api_page_display_content_response.ApiPageDisplayContentResponse"
    """The content shown on the page."""
    try_it_state: "capo_apiportal.types.try_it_state.TryItState"
    """Whether Try-It is enabled on the page."""
    updated_at: "datetime.datetime"
    """When the resource was last updated."""
    status: "capo_apiportal.types.status.Status"
    """The status of the page content: `IN_PROGRESS` while it is generated, then `AVAILABLE` or `FAILED`."""
    raw_display_content: NotRequired["str"]
    """The Markdown body of the page. Returned only when `includeRawDisplayContent` is `true`."""
    status_exception: NotRequired[
        "capo_apiportal.types.product_api_page_status_exception.ProductApiPageStatusException"
    ]
    tags: NotRequired["capo_apiportal.types.tags.Tags"]


# --- restJson1 ser/de ---
def serialize_json(value: GetProductApiPageResponse) -> dict:
    out: dict = {}
    out["productApiPageId"] = value["product_api_page_id"]
    out["productApiPageArn"] = value["product_api_page_arn"]
    import capo_apiportal.types.api_id

    out["apiId"] = capo_apiportal.types.api_id.serialize_json(value["api_id"])
    import capo_apiportal.types.api_page_display_content_response

    out["displayContent"] = (
        capo_apiportal.types.api_page_display_content_response.serialize_json(
            value["display_content"]
        )
    )
    import capo_apiportal.types.try_it_state

    out["tryItState"] = capo_apiportal.types.try_it_state.serialize_json(
        value["try_it_state"]
    )
    import capo_apiportal.types._prelude.timestamp

    out["updatedAt"] = capo_apiportal.types._prelude.timestamp.serialize_json(
        value["updated_at"]
    )
    import capo_apiportal.types.status

    out["status"] = capo_apiportal.types.status.serialize_json(value["status"])
    if "raw_display_content" in value:
        out["rawDisplayContent"] = value["raw_display_content"]
    if "status_exception" in value:
        import capo_apiportal.types.product_api_page_status_exception

        out["statusException"] = (
            capo_apiportal.types.product_api_page_status_exception.serialize_json(
                value["status_exception"]
            )
        )
    if "tags" in value:
        import capo_apiportal.types.tags

        out["tags"] = capo_apiportal.types.tags.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> GetProductApiPageResponse:
    out: GetProductApiPageResponse = {}  # type: ignore[typeddict-item]
    if data.get("productApiPageId") is not None:
        out["product_api_page_id"] = data["productApiPageId"]
    else:
        out["product_api_page_id"] = ""
    if data.get("productApiPageArn") is not None:
        out["product_api_page_arn"] = data["productApiPageArn"]
    else:
        out["product_api_page_arn"] = ""
    if data.get("apiId") is not None:
        import capo_apiportal.types.api_id

        out["api_id"] = capo_apiportal.types.api_id.deserialize_json(data["apiId"])
    else:
        raise DeserializationError("GetProductApiPageResponse.api_id required")
    if data.get("displayContent") is not None:
        import capo_apiportal.types.api_page_display_content_response

        out["display_content"] = (
            capo_apiportal.types.api_page_display_content_response.deserialize_json(
                data["displayContent"]
            )
        )
    else:
        raise DeserializationError("GetProductApiPageResponse.display_content required")
    if data.get("tryItState") is not None:
        import capo_apiportal.types.try_it_state

        out["try_it_state"] = capo_apiportal.types.try_it_state.deserialize_json(
            data["tryItState"]
        )
    else:
        import typing

        out["try_it_state"] = typing.cast(
            "capo_apiportal.types.try_it_state.TryItState", ""
        )
    if data.get("updatedAt") is not None:
        import capo_apiportal.types._prelude.timestamp

        out["updated_at"] = capo_apiportal.types._prelude.timestamp.deserialize_json(
            data["updatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("status") is not None:
        import capo_apiportal.types.status

        out["status"] = capo_apiportal.types.status.deserialize_json(data["status"])
    else:
        import typing

        out["status"] = typing.cast("capo_apiportal.types.status.Status", "")
    if data.get("rawDisplayContent") is not None:
        out["raw_display_content"] = data["rawDisplayContent"]
    if data.get("statusException") is not None:
        import capo_apiportal.types.product_api_page_status_exception

        out["status_exception"] = (
            capo_apiportal.types.product_api_page_status_exception.deserialize_json(
                data["statusException"]
            )
        )
    if data.get("tags") is not None:
        import capo_apiportal.types.tags

        out["tags"] = capo_apiportal.types.tags.deserialize_json(data["tags"])
    return out
