"""Generated from Smithy shape ``com.amazonaws.healthlake#UpdateDataTransformationProfileRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_healthlake.types.change_description
    import capo_healthlake.types.profile_id_string
    import capo_healthlake.types.profile_mapping


class UpdateDataTransformationProfileRequest(TypedDict, closed=True):
    profile_id: "capo_healthlake.types.profile_id_string.ProfileIdString"
    """<p>The unique identifier of the profile to update.</p>"""
    profile_mapping: "capo_healthlake.types.profile_mapping.ProfileMapping"
    """<p>The new profile content for the DRAFT version. This is a full replacement of all profile files.</p>"""
    change_description: NotRequired[
        "capo_healthlake.types.change_description.ChangeDescription"
    ]
    """<p>A description of what changed in this update.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UpdateDataTransformationProfileRequest) -> dict:
    out: dict = {}
    out["ProfileId"] = value["profile_id"]
    import capo_healthlake.types.profile_mapping

    out["ProfileMapping"] = (
        capo_healthlake.types.profile_mapping._serialize_aws_json_1_0(
            value["profile_mapping"]
        )
    )
    if "change_description" in value:
        out["ChangeDescription"] = value["change_description"]
    return out


def _redact_sensitive(value: UpdateDataTransformationProfileRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "profile_mapping" in value:
        out["profile_mapping"] = "*** Sensitive Data Redacted ***"
    return out
