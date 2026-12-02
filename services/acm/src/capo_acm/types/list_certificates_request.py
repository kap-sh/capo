"""Generated from Smithy shape ``com.amazonaws.acm#ListCertificatesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.certificate_key_pair_origins
    import capo_acm.types.certificate_statuses
    import capo_acm.types.filters
    import capo_acm.types.max_items
    import capo_acm.types.next_token
    import capo_acm.types.root_hierarchy_types
    import capo_acm.types.sort_by
    import capo_acm.types.sort_order


class ListCertificatesRequest(TypedDict, closed=True):
    certificate_statuses: NotRequired[
        "capo_acm.types.certificate_statuses.CertificateStatuses"
    ]
    """<p>Filter the certificate list by status value.</p>"""
    certificate_key_pair_origins: NotRequired[
        "capo_acm.types.certificate_key_pair_origins.CertificateKeyPairOrigins"
    ]
    """<p>Filter the certificate list by certificate key pair origin. Specify one or more <code>CertificateKeyPairOrigin</code> values. Default filtering returns only certificates with key pair origin of <code>AWS_MANAGED</code> and <code>CUSTOMER_PROVIDED</code>.</p>"""
    root_hierarchy_types: NotRequired[
        "capo_acm.types.root_hierarchy_types.RootHierarchyTypes"
    ]
    """<p>Filter the certificate list by root hierarchy type. Specify one or more <code>RootHierarchyType</code> values. By default, this action does not return certificates with a <code>RootHierarchyType</code> of <code>N2_AMAZON_MANAGED</code> or <code>N2_SFG2_AMAZON_MANAGED</code>. To list only Amazon N2 certificates, specify one or both of these values in the <code>RootHierarchyTypes</code> filter.</p>"""
    includes: NotRequired["capo_acm.types.filters.Filters"]
    """<p>Filter the certificate list. For more information, see the <a>Filters</a> structure.</p>"""
    next_token: NotRequired["capo_acm.types.next_token.NextToken"]
    """<p>Use this parameter only when paginating results and only in a subsequent request after you receive a response with truncated results. Set it to the value of <code>NextToken</code> from the response you just received.</p>"""
    max_items: NotRequired["capo_acm.types.max_items.MaxItems"]
    """<p>Use this parameter when paginating results to specify the maximum number of items to return in the response. If additional items exist beyond the number you specify, the <code>NextToken</code> element is sent in the response. Use this <code>NextToken</code> value in a subsequent request to retrieve additional items.</p>"""
    sort_by: NotRequired["capo_acm.types.sort_by.SortBy"]
    """<p>Specifies the field to sort results by. If you specify <code>SortBy</code>, you must also specify <code>SortOrder</code>.</p>"""
    sort_order: NotRequired["capo_acm.types.sort_order.SortOrder"]
    """<p>Specifies the order of sorted results. If you specify <code>SortOrder</code>, you must also specify <code>SortBy</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListCertificatesRequest) -> dict:
    out: dict = {}
    if "certificate_statuses" in value:
        import capo_acm.types.certificate_statuses

        out["CertificateStatuses"] = (
            capo_acm.types.certificate_statuses.serialize_aws_json_1_1(
                value["certificate_statuses"]
            )
        )
    if "certificate_key_pair_origins" in value:
        import capo_acm.types.certificate_key_pair_origins

        out["CertificateKeyPairOrigins"] = (
            capo_acm.types.certificate_key_pair_origins.serialize_aws_json_1_1(
                value["certificate_key_pair_origins"]
            )
        )
    if "root_hierarchy_types" in value:
        import capo_acm.types.root_hierarchy_types

        out["RootHierarchyTypes"] = (
            capo_acm.types.root_hierarchy_types.serialize_aws_json_1_1(
                value["root_hierarchy_types"]
            )
        )
    if "includes" in value:
        import capo_acm.types.filters

        out["Includes"] = capo_acm.types.filters.serialize_aws_json_1_1(
            value["includes"]
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_items" in value:
        out["MaxItems"] = value["max_items"]
    if "sort_by" in value:
        import capo_acm.types.sort_by

        out["SortBy"] = capo_acm.types.sort_by.serialize_aws_json_1_1(value["sort_by"])
    if "sort_order" in value:
        import capo_acm.types.sort_order

        out["SortOrder"] = capo_acm.types.sort_order.serialize_aws_json_1_1(
            value["sort_order"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> ListCertificatesRequest:
    out: ListCertificatesRequest = {}  # type: ignore[typeddict-item]
    if data.get("CertificateStatuses") is not None:
        import capo_acm.types.certificate_statuses

        out["certificate_statuses"] = (
            capo_acm.types.certificate_statuses.deserialize_aws_json_1_1(
                data["CertificateStatuses"]
            )
        )
    if data.get("CertificateKeyPairOrigins") is not None:
        import capo_acm.types.certificate_key_pair_origins

        out["certificate_key_pair_origins"] = (
            capo_acm.types.certificate_key_pair_origins.deserialize_aws_json_1_1(
                data["CertificateKeyPairOrigins"]
            )
        )
    if data.get("RootHierarchyTypes") is not None:
        import capo_acm.types.root_hierarchy_types

        out["root_hierarchy_types"] = (
            capo_acm.types.root_hierarchy_types.deserialize_aws_json_1_1(
                data["RootHierarchyTypes"]
            )
        )
    if data.get("Includes") is not None:
        import capo_acm.types.filters

        out["includes"] = capo_acm.types.filters.deserialize_aws_json_1_1(
            data["Includes"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MaxItems") is not None:
        out["max_items"] = data["MaxItems"]
    if data.get("SortBy") is not None:
        import capo_acm.types.sort_by

        out["sort_by"] = capo_acm.types.sort_by.deserialize_aws_json_1_1(data["SortBy"])
    if data.get("SortOrder") is not None:
        import capo_acm.types.sort_order

        out["sort_order"] = capo_acm.types.sort_order.deserialize_aws_json_1_1(
            data["SortOrder"]
        )
    return out
