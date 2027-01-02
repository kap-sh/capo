"""Generated from Smithy shape ``com.amazonaws.apigateway#DomainNameAccessAssociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.access_association_source_type
    import capo_api_gateway.types.map_of_string_to_string
    import capo_api_gateway.types.string


class DomainNameAccessAssociation(TypedDict, closed=True):
    domain_name_access_association_arn: NotRequired[
        "capo_api_gateway.types.string.String"
    ]
    """<p>The ARN of the domain name access association resource. </p>"""
    domain_name_arn: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The ARN of the domain name. </p>"""
    access_association_source_type: NotRequired[
        "capo_api_gateway.types.access_association_source_type.AccessAssociationSourceType"
    ]
    """<p> The type of the domain name access association source. </p>"""
    access_association_source: NotRequired["capo_api_gateway.types.string.String"]
    """<p> The ARN of the domain name access association source. For a VPCE, the ARN must be a VPC endpoint. </p>"""
    tags: NotRequired[
        "capo_api_gateway.types.map_of_string_to_string.MapOfStringToString"
    ]
    """<p> The collection of tags. Each tag element is associated with a given resource. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DomainNameAccessAssociation:
    out: DomainNameAccessAssociation = {}  # type: ignore[typeddict-item]
    if data.get("domainNameAccessAssociationArn") is not None:
        out["domain_name_access_association_arn"] = data[
            "domainNameAccessAssociationArn"
        ]
    if data.get("domainNameArn") is not None:
        out["domain_name_arn"] = data["domainNameArn"]
    if data.get("accessAssociationSourceType") is not None:
        import capo_api_gateway.types.access_association_source_type

        out["access_association_source_type"] = (
            capo_api_gateway.types.access_association_source_type._deserialize_json(
                data["accessAssociationSourceType"]
            )
        )
    if data.get("accessAssociationSource") is not None:
        out["access_association_source"] = data["accessAssociationSource"]
    if data.get("tags") is not None:
        import capo_api_gateway.types.map_of_string_to_string

        out["tags"] = capo_api_gateway.types.map_of_string_to_string._deserialize_json(
            data["tags"]
        )
    return out
