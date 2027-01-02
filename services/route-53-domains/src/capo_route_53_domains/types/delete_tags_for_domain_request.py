"""Generated from Smithy shape ``com.amazonaws.route53domains#DeleteTagsForDomainRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route_53_domains.types.domain_name
    import capo_route_53_domains.types.tag_key_list


class DeleteTagsForDomainRequest(TypedDict, closed=True):
    domain_name: "capo_route_53_domains.types.domain_name.DomainName"
    """<p>The domain for which you want to delete one or more tags.</p>"""
    tags_to_delete: "capo_route_53_domains.types.tag_key_list.TagKeyList"
    """<p>A list of tag keys to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteTagsForDomainRequest) -> dict:
    out: dict = {}
    out["DomainName"] = value["domain_name"]
    import capo_route_53_domains.types.tag_key_list

    out["TagsToDelete"] = (
        capo_route_53_domains.types.tag_key_list._serialize_aws_json_1_1(
            value["tags_to_delete"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteTagsForDomainRequest) -> dict:
    out: dict = {}
    out["DomainName"] = value["domain_name"]
    import capo_route_53_domains.types.tag_key_list

    out["TagsToDelete"] = capo_route_53_domains.types.tag_key_list._serialize_cbor(
        value["tags_to_delete"]
    )
    return out
