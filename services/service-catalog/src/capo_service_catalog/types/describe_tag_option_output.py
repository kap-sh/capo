"""Generated from Smithy shape ``com.amazonaws.servicecatalog#DescribeTagOptionOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog.types.tag_option_detail


class DescribeTagOptionOutput(TypedDict, closed=True):
    tag_option_detail: NotRequired[
        "capo_service_catalog.types.tag_option_detail.TagOptionDetail"
    ]
    """<p>Information about the TagOption.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeTagOptionOutput:
    out: DescribeTagOptionOutput = {}  # type: ignore[typeddict-item]
    if data.get("TagOptionDetail") is not None:
        import capo_service_catalog.types.tag_option_detail

        out["tag_option_detail"] = (
            capo_service_catalog.types.tag_option_detail._deserialize_aws_json_1_1(
                data["TagOptionDetail"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeTagOptionOutput:
    out: DescribeTagOptionOutput = {}  # type: ignore[typeddict-item]
    if data.get("TagOptionDetail") is not None:
        import capo_service_catalog.types.tag_option_detail

        out["tag_option_detail"] = (
            capo_service_catalog.types.tag_option_detail._deserialize_cbor(
                data["TagOptionDetail"]
            )
        )
    return out
