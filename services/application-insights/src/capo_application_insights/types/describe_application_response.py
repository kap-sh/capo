"""Generated from Smithy shape ``com.amazonaws.applicationinsights#DescribeApplicationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_insights.types.application_info


class DescribeApplicationResponse(TypedDict, closed=True):
    application_info: NotRequired[
        "capo_application_insights.types.application_info.ApplicationInfo"
    ]
    """<p>Information about the application.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeApplicationResponse:
    out: DescribeApplicationResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationInfo") is not None:
        import capo_application_insights.types.application_info

        out["application_info"] = (
            capo_application_insights.types.application_info._deserialize_aws_json_1_1(
                data["ApplicationInfo"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeApplicationResponse:
    out: DescribeApplicationResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationInfo") is not None:
        import capo_application_insights.types.application_info

        out["application_info"] = (
            capo_application_insights.types.application_info._deserialize_cbor(
                data["ApplicationInfo"]
            )
        )
    return out
