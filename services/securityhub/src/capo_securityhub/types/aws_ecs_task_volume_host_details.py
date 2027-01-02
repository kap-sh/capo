"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEcsTaskVolumeHostDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsEcsTaskVolumeHostDetails(TypedDict, closed=True):
    source_path: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>When the <code>host</code> parameter is used, specify a <code>sourcePath</code> to declare the path on the host container instance that's presented to the container. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEcsTaskVolumeHostDetails) -> dict:
    out: dict = {}
    if "source_path" in value:
        out["SourcePath"] = value["source_path"]
    return out


def _deserialize_json(data: dict) -> AwsEcsTaskVolumeHostDetails:
    out: AwsEcsTaskVolumeHostDetails = {}  # type: ignore[typeddict-item]
    if data.get("SourcePath") is not None:
        out["source_path"] = data["SourcePath"]
    return out
