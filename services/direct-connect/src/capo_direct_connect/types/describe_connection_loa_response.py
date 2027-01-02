"""Generated from Smithy shape ``com.amazonaws.directconnect#DescribeConnectionLoaResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_direct_connect.types.loa


class DescribeConnectionLoaResponse(TypedDict, closed=True):
    loa: NotRequired["capo_direct_connect.types.loa.Loa"]
    """<p>The Letter of Authorization - Connecting Facility Assignment (LOA-CFA).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeConnectionLoaResponse:
    out: DescribeConnectionLoaResponse = {}  # type: ignore[typeddict-item]
    if data.get("loa") is not None:
        import capo_direct_connect.types.loa

        out["loa"] = capo_direct_connect.types.loa._deserialize_aws_json_1_1(
            data["loa"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeConnectionLoaResponse:
    out: DescribeConnectionLoaResponse = {}  # type: ignore[typeddict-item]
    if data.get("loa") is not None:
        import capo_direct_connect.types.loa

        out["loa"] = capo_direct_connect.types.loa._deserialize_cbor(data["loa"])
    return out
