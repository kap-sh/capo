"""Generated from Smithy shape ``com.amazonaws.licensemanager#GetGrantResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.grant


class GetGrantResponse(TypedDict, closed=True):
    grant: NotRequired["capo_license_manager.types.grant.Grant"]
    """<p>Grant details.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetGrantResponse:
    out: GetGrantResponse = {}  # type: ignore[typeddict-item]
    if data.get("Grant") is not None:
        import capo_license_manager.types.grant

        out["grant"] = capo_license_manager.types.grant._deserialize_aws_json_1_1(
            data["Grant"]
        )
    return out
