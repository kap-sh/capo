"""Generated from Smithy shape ``com.amazonaws.transfer#UpdateProfileRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transfer.types.certificate_ids
    import capo_transfer.types.profile_id


class UpdateProfileRequest(TypedDict, closed=True):
    profile_id: "capo_transfer.types.profile_id.ProfileId"
    """<p>The identifier of the profile object that you are updating.</p>"""
    certificate_ids: NotRequired["capo_transfer.types.certificate_ids.CertificateIds"]
    """<p>An array of identifiers for the imported certificates. You use this identifier for working with profiles and partner profiles.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateProfileRequest) -> dict:
    out: dict = {}
    out["ProfileId"] = value["profile_id"]
    if "certificate_ids" in value:
        import capo_transfer.types.certificate_ids

        out["CertificateIds"] = (
            capo_transfer.types.certificate_ids._serialize_aws_json_1_1(
                value["certificate_ids"]
            )
        )
    return out
