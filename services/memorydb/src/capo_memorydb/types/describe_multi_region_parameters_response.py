"""Generated from Smithy shape ``com.amazonaws.memorydb#DescribeMultiRegionParametersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_memorydb.types.multi_region_parameters_list
    import capo_memorydb.types.string


class DescribeMultiRegionParametersResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_memorydb.types.string.String"]
    """<p>An optional token to include in the response. If this token is provided, the response includes only results beyond the token, up to the value specified by MaxResults.</p>"""
    multi_region_parameters: NotRequired[
        "capo_memorydb.types.multi_region_parameters_list.MultiRegionParametersList"
    ]
    """<p>A list of parameters specific to a particular multi-region parameter group. Each element in the list contains detailed information about one parameter.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeMultiRegionParametersResponse:
    out: DescribeMultiRegionParametersResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MultiRegionParameters") is not None:
        import capo_memorydb.types.multi_region_parameters_list

        out["multi_region_parameters"] = (
            capo_memorydb.types.multi_region_parameters_list._deserialize_aws_json_1_1(
                data["MultiRegionParameters"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeMultiRegionParametersResponse:
    out: DescribeMultiRegionParametersResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MultiRegionParameters") is not None:
        import capo_memorydb.types.multi_region_parameters_list

        out["multi_region_parameters"] = (
            capo_memorydb.types.multi_region_parameters_list._deserialize_cbor(
                data["MultiRegionParameters"]
            )
        )
    return out
