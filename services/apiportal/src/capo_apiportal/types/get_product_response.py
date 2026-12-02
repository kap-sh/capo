"""Generated from Smithy shape ``com.amazonaws.apiportal#GetProductResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_apiportal.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_apiportal.types.api_selection_configuration
    import capo_apiportal.types.display_order
    import capo_apiportal.types.product_arn
    import capo_apiportal.types.product_description
    import capo_apiportal.types.product_failure_reason
    import capo_apiportal.types.product_id
    import capo_apiportal.types.product_name
    import capo_apiportal.types.product_status
    import capo_apiportal.types.tags


class GetProductResponse(TypedDict, closed=True):
    product_id: "capo_apiportal.types.product_id.ProductId"
    """The identifier of the product."""
    product_arn: "capo_apiportal.types.product_arn.ProductArn"
    """The ARN of the product."""
    display_name: "capo_apiportal.types.product_name.ProductName"
    """The name of the product, from 1 to 255 characters."""
    display_order: "capo_apiportal.types.display_order.DisplayOrder"
    """The order of the product's pages and API page sections in the portal navigation."""
    description: "capo_apiportal.types.product_description.ProductDescription"
    """A description of the product, up to 1024 characters."""
    updated_at: "datetime.datetime"
    """When the resource was last updated."""
    tags: NotRequired["capo_apiportal.types.tags.Tags"]
    api_selection_configuration: NotRequired[
        "capo_apiportal.types.api_selection_configuration.ApiSelectionConfiguration"
    ]
    """How Managed APIs are selected for the product."""
    status: NotRequired["capo_apiportal.types.product_status.ProductStatus"]
    failure_reason: NotRequired[
        "capo_apiportal.types.product_failure_reason.ProductFailureReason"
    ]


# --- restJson1 ser/de ---
def serialize_json(value: GetProductResponse) -> dict:
    out: dict = {}
    out["productId"] = value["product_id"]
    out["productArn"] = value["product_arn"]
    out["displayName"] = value["display_name"]
    import capo_apiportal.types.display_order

    out["displayOrder"] = capo_apiportal.types.display_order.serialize_json(
        value["display_order"]
    )
    out["description"] = value["description"]
    import capo_apiportal.types._prelude.timestamp

    out["updatedAt"] = capo_apiportal.types._prelude.timestamp.serialize_json(
        value["updated_at"]
    )
    if "tags" in value:
        import capo_apiportal.types.tags

        out["tags"] = capo_apiportal.types.tags.serialize_json(value["tags"])
    if "api_selection_configuration" in value:
        import capo_apiportal.types.api_selection_configuration

        out["apiSelectionConfiguration"] = (
            capo_apiportal.types.api_selection_configuration.serialize_json(
                value["api_selection_configuration"]
            )
        )
    if "status" in value:
        import capo_apiportal.types.product_status

        out["status"] = capo_apiportal.types.product_status.serialize_json(
            value["status"]
        )
    if "failure_reason" in value:
        import capo_apiportal.types.product_failure_reason

        out["failureReason"] = (
            capo_apiportal.types.product_failure_reason.serialize_json(
                value["failure_reason"]
            )
        )
    return out


def deserialize_json(data: dict) -> GetProductResponse:
    out: GetProductResponse = {}  # type: ignore[typeddict-item]
    if data.get("productId") is not None:
        out["product_id"] = data["productId"]
    else:
        out["product_id"] = ""
    if data.get("productArn") is not None:
        out["product_arn"] = data["productArn"]
    else:
        out["product_arn"] = ""
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    else:
        out["display_name"] = ""
    if data.get("displayOrder") is not None:
        import capo_apiportal.types.display_order

        out["display_order"] = capo_apiportal.types.display_order.deserialize_json(
            data["displayOrder"]
        )
    else:
        raise DeserializationError("GetProductResponse.display_order required")
    if data.get("description") is not None:
        out["description"] = data["description"]
    else:
        out["description"] = ""
    if data.get("updatedAt") is not None:
        import capo_apiportal.types._prelude.timestamp

        out["updated_at"] = capo_apiportal.types._prelude.timestamp.deserialize_json(
            data["updatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("tags") is not None:
        import capo_apiportal.types.tags

        out["tags"] = capo_apiportal.types.tags.deserialize_json(data["tags"])
    if data.get("apiSelectionConfiguration") is not None:
        import capo_apiportal.types.api_selection_configuration

        out["api_selection_configuration"] = (
            capo_apiportal.types.api_selection_configuration.deserialize_json(
                data["apiSelectionConfiguration"]
            )
        )
    if data.get("status") is not None:
        import capo_apiportal.types.product_status

        out["status"] = capo_apiportal.types.product_status.deserialize_json(
            data["status"]
        )
    if data.get("failureReason") is not None:
        import capo_apiportal.types.product_failure_reason

        out["failure_reason"] = (
            capo_apiportal.types.product_failure_reason.deserialize_json(
                data["failureReason"]
            )
        )
    return out
