"""Generated from Smithy shape ``com.amazonaws.wafv2#GenerateMobileSdkReleaseUrlRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.platform
    import capo_wafv2.types.version_key_string


class GenerateMobileSdkReleaseUrlRequest(TypedDict, closed=True):
    platform: "capo_wafv2.types.platform.Platform"
    """<p>The device platform.</p>"""
    release_version: "capo_wafv2.types.version_key_string.VersionKeyString"
    """<p>The release version. For the latest available version, specify <code>LATEST</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GenerateMobileSdkReleaseUrlRequest) -> dict:
    out: dict = {}
    import capo_wafv2.types.platform

    out["Platform"] = capo_wafv2.types.platform._serialize_aws_json_1_1(
        value["platform"]
    )
    out["ReleaseVersion"] = value["release_version"]
    return out
