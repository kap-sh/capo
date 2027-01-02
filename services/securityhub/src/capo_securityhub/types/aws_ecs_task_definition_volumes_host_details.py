"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEcsTaskDefinitionVolumesHostDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsEcsTaskDefinitionVolumesHostDetails(TypedDict, closed=True):
    source_path: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The path on the host container instance that is presented to the container.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEcsTaskDefinitionVolumesHostDetails) -> dict:
    out: dict = {}
    if "source_path" in value:
        out["SourcePath"] = value["source_path"]
    return out


def _deserialize_json(data: dict) -> AwsEcsTaskDefinitionVolumesHostDetails:
    out: AwsEcsTaskDefinitionVolumesHostDetails = {}  # type: ignore[typeddict-item]
    if data.get("SourcePath") is not None:
        out["source_path"] = data["SourcePath"]
    return out
