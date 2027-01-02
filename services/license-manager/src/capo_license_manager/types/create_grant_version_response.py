"""Generated from Smithy shape ``com.amazonaws.licensemanager#CreateGrantVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.arn
    import capo_license_manager.types.grant_status
    import capo_license_manager.types.string


class CreateGrantVersionResponse(TypedDict, closed=True):
    grant_arn: NotRequired["capo_license_manager.types.arn.Arn"]
    """<p>Grant ARN.</p>"""
    status: NotRequired["capo_license_manager.types.grant_status.GrantStatus"]
    """<p>Grant status.</p>"""
    version: NotRequired["capo_license_manager.types.string.String"]
    """<p>New version of the grant.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateGrantVersionResponse:
    out: CreateGrantVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("GrantArn") is not None:
        out["grant_arn"] = data["GrantArn"]
    if data.get("Status") is not None:
        import capo_license_manager.types.grant_status

        out["status"] = (
            capo_license_manager.types.grant_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    return out
