"""Generated from Smithy shape ``com.amazonaws.apiportal#Section``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.product_api_page_arn_list


class Section(TypedDict, closed=True):
    section_name: NotRequired["str"]
    """Shown in the portal navigation. Same bound as page titles and operation names, and no control characters (the service rejects a blank name)."""
    product_api_page_arns: NotRequired[
        "capo_apiportal.types.product_api_page_arn_list.ProductApiPageArnList"
    ]


# --- restJson1 ser/de ---
def serialize_json(value: Section) -> dict:
    out: dict = {}
    if "section_name" in value:
        out["sectionName"] = value["section_name"]
    if "product_api_page_arns" in value:
        import capo_apiportal.types.product_api_page_arn_list

        out["productApiPageArns"] = (
            capo_apiportal.types.product_api_page_arn_list.serialize_json(
                value["product_api_page_arns"]
            )
        )
    return out


def deserialize_json(data: dict) -> Section:
    out: Section = {}  # type: ignore[typeddict-item]
    if data.get("sectionName") is not None:
        out["section_name"] = data["sectionName"]
    if data.get("productApiPageArns") is not None:
        import capo_apiportal.types.product_api_page_arn_list

        out["product_api_page_arns"] = (
            capo_apiportal.types.product_api_page_arn_list.deserialize_json(
                data["productApiPageArns"]
            )
        )
    return out
