"""Generated from Smithy shape ``com.amazonaws.wafv2#GetMobileSdkReleaseResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.mobile_sdk_release


class GetMobileSdkReleaseResponse(TypedDict, closed=True):
    mobile_sdk_release: NotRequired[
        "capo_wafv2.types.mobile_sdk_release.MobileSdkRelease"
    ]
    """<p>Information for a specified SDK release, including release notes and tags.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetMobileSdkReleaseResponse:
    out: GetMobileSdkReleaseResponse = {}  # type: ignore[typeddict-item]
    if data.get("MobileSdkRelease") is not None:
        import capo_wafv2.types.mobile_sdk_release

        out["mobile_sdk_release"] = (
            capo_wafv2.types.mobile_sdk_release._deserialize_aws_json_1_1(
                data["MobileSdkRelease"]
            )
        )
    return out
