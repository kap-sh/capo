"""Generated from Smithy shape ``com.amazonaws.imagebuilder#GetComponentPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.component_build_version_arn


class GetComponentPolicyRequest(TypedDict, closed=True):
    component_arn: (
        "capo_imagebuilder.types.component_build_version_arn.ComponentBuildVersionArn"
    )
    """<p>The Amazon Resource Name (ARN) of the component whose policy you want to retrieve.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetComponentPolicyRequest) -> dict:
    out: dict = {}
    return out
