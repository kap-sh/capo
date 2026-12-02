"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#CaseStudyResource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.case_study_resource_type
    import capo_marketplace_discovery.types.resource_content_type


class CaseStudyResource(TypedDict, closed=True):
    content_type: (
        "capo_marketplace_discovery.types.resource_content_type.ResourceContentType"
    )
    """<p>The format of the resource value.</p>"""
    value: "str"
    """<p>The resource value, such as a URL.</p>"""
    display_name: NotRequired["str"]
    """<p>The resource name displayed to you.</p>"""
    resource_type: "capo_marketplace_discovery.types.case_study_resource_type.CaseStudyResourceType"
    """<p>The type of case study resource.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CaseStudyResource) -> dict:
    out: dict = {}
    import capo_marketplace_discovery.types.resource_content_type

    out["contentType"] = (
        capo_marketplace_discovery.types.resource_content_type.serialize_json(
            value["content_type"]
        )
    )
    out["value"] = value["value"]
    if "display_name" in value:
        out["displayName"] = value["display_name"]
    import capo_marketplace_discovery.types.case_study_resource_type

    out["resourceType"] = (
        capo_marketplace_discovery.types.case_study_resource_type.serialize_json(
            value["resource_type"]
        )
    )
    return out


def deserialize_json(data: dict) -> CaseStudyResource:
    out: CaseStudyResource = {}  # type: ignore[typeddict-item]
    if data.get("contentType") is not None:
        import capo_marketplace_discovery.types.resource_content_type

        out["content_type"] = (
            capo_marketplace_discovery.types.resource_content_type.deserialize_json(
                data["contentType"]
            )
        )
    else:
        import typing

        out["content_type"] = typing.cast(
            "capo_marketplace_discovery.types.resource_content_type.ResourceContentType",
            "",
        )
    if data.get("value") is not None:
        out["value"] = data["value"]
    else:
        out["value"] = ""
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("resourceType") is not None:
        import capo_marketplace_discovery.types.case_study_resource_type

        out["resource_type"] = (
            capo_marketplace_discovery.types.case_study_resource_type.deserialize_json(
                data["resourceType"]
            )
        )
    else:
        import typing

        out["resource_type"] = typing.cast(
            "capo_marketplace_discovery.types.case_study_resource_type.CaseStudyResourceType",
            "",
        )
    return out
