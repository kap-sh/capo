"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEcsTaskDefinitionContainerDefinitionsVolumesFromDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.boolean
    import capo_securityhub.types.non_empty_string


class AwsEcsTaskDefinitionContainerDefinitionsVolumesFromDetails(
    TypedDict, closed=True
):
    read_only: NotRequired["capo_securityhub.types.boolean.Boolean"]
    """<p>Whether the container has read-only access to the volume.</p>"""
    source_container: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The name of another container within the same task definition from which to mount volumes.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(
    value: AwsEcsTaskDefinitionContainerDefinitionsVolumesFromDetails,
) -> dict:
    out: dict = {}
    if "read_only" in value:
        out["ReadOnly"] = value["read_only"]
    if "source_container" in value:
        out["SourceContainer"] = value["source_container"]
    return out


def _deserialize_json(
    data: dict,
) -> AwsEcsTaskDefinitionContainerDefinitionsVolumesFromDetails:
    out: AwsEcsTaskDefinitionContainerDefinitionsVolumesFromDetails = {}  # type: ignore[typeddict-item]
    if data.get("ReadOnly") is not None:
        out["read_only"] = data["ReadOnly"]
    if data.get("SourceContainer") is not None:
        out["source_container"] = data["SourceContainer"]
    return out
