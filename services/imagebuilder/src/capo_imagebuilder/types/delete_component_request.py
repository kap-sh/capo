"""Generated from Smithy shape ``com.amazonaws.imagebuilder#DeleteComponentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.component_build_version_arn


class DeleteComponentRequest(TypedDict, closed=True):
    component_build_version_arn: (
        "capo_imagebuilder.types.component_build_version_arn.ComponentBuildVersionArn"
    )
    """<p>The Amazon Resource Name (ARN) of the component build version to delete.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteComponentRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteComponentRequest:
    out: DeleteComponentRequest = {}  # type: ignore[typeddict-item]
    if data.get("componentBuildVersionArn") is not None:
        out["component_build_version_arn"] = data["componentBuildVersionArn"]
    else:
        out["component_build_version_arn"] = ""
    return out
