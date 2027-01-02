"""Generated from Smithy shape ``com.amazonaws.sagemaker#AvailableUpgrade``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.major_minor_version
    import capo_sagemaker.types.release_notes_list


class AvailableUpgrade(TypedDict, closed=True):
    version: NotRequired["capo_sagemaker.types.major_minor_version.MajorMinorVersion"]
    """<p>The semantic version number of the available upgrade for the SageMaker Partner AI App.</p>"""
    release_notes: NotRequired[
        "capo_sagemaker.types.release_notes_list.ReleaseNotesList"
    ]
    """<p>A list of release notes describing the changes and improvements included in the available upgrade version.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AvailableUpgrade:
    out: AvailableUpgrade = {}  # type: ignore[typeddict-item]
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    if data.get("ReleaseNotes") is not None:
        import capo_sagemaker.types.release_notes_list

        out["release_notes"] = (
            capo_sagemaker.types.release_notes_list._deserialize_aws_json_1_1(
                data["ReleaseNotes"]
            )
        )
    return out
