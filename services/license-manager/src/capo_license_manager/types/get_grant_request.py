"""Generated from Smithy shape ``com.amazonaws.licensemanager#GetGrantRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.arn
    import capo_license_manager.types.string


class GetGrantRequest(TypedDict, closed=True):
    grant_arn: "capo_license_manager.types.arn.Arn"
    """<p>Amazon Resource Name (ARN) of the grant.</p>"""
    version: NotRequired["capo_license_manager.types.string.String"]
    """<p>Grant version.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetGrantRequest) -> dict:
    out: dict = {}
    out["GrantArn"] = value["grant_arn"]
    if "version" in value:
        out["Version"] = value["version"]
    return out
