"""Generated from Smithy shape ``com.amazonaws.directconnect#DescribeInterconnectLoaRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_direct_connect.types.interconnect_id
    import capo_direct_connect.types.loa_content_type
    import capo_direct_connect.types.provider_name


class DescribeInterconnectLoaRequest(TypedDict, closed=True):
    interconnect_id: "capo_direct_connect.types.interconnect_id.InterconnectId"
    """<p>The ID of the interconnect.</p>"""
    provider_name: NotRequired["capo_direct_connect.types.provider_name.ProviderName"]
    """<p>The name of the service provider who establishes connectivity on your behalf. If you supply this parameter, the LOA-CFA lists the provider name alongside your company name as the requester of the cross connect.</p>"""
    loa_content_type: NotRequired[
        "capo_direct_connect.types.loa_content_type.LoaContentType"
    ]
    """<p>The standard media type for the LOA-CFA document. The only supported value is application/pdf.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeInterconnectLoaRequest) -> dict:
    out: dict = {}
    out["interconnectId"] = value["interconnect_id"]
    if "provider_name" in value:
        out["providerName"] = value["provider_name"]
    if "loa_content_type" in value:
        import capo_direct_connect.types.loa_content_type

        out["loaContentType"] = (
            capo_direct_connect.types.loa_content_type._serialize_aws_json_1_1(
                value["loa_content_type"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeInterconnectLoaRequest) -> dict:
    out: dict = {}
    out["interconnectId"] = value["interconnect_id"]
    if "provider_name" in value:
        out["providerName"] = value["provider_name"]
    if "loa_content_type" in value:
        import capo_direct_connect.types.loa_content_type

        out["loaContentType"] = (
            capo_direct_connect.types.loa_content_type._serialize_cbor(
                value["loa_content_type"]
            )
        )
    return out
