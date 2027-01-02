"""Generated from Smithy shape ``com.amazonaws.route53domains#ListTagsForDomainResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route_53_domains.types.tag_list


class ListTagsForDomainResponse(TypedDict, closed=True):
    tag_list: NotRequired["capo_route_53_domains.types.tag_list.TagList"]
    """<p>A list of the tags that are associated with the specified domain.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTagsForDomainResponse:
    out: ListTagsForDomainResponse = {}  # type: ignore[typeddict-item]
    if data.get("TagList") is not None:
        import capo_route_53_domains.types.tag_list

        out["tag_list"] = (
            capo_route_53_domains.types.tag_list._deserialize_aws_json_1_1(
                data["TagList"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListTagsForDomainResponse:
    out: ListTagsForDomainResponse = {}  # type: ignore[typeddict-item]
    if data.get("TagList") is not None:
        import capo_route_53_domains.types.tag_list

        out["tag_list"] = capo_route_53_domains.types.tag_list._deserialize_cbor(
            data["TagList"]
        )
    return out
