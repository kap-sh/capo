"""Generated from Smithy shape ``com.amazonaws.backup#CreateFrameworkOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.arn
    import capo_backup.types.framework_name


class CreateFrameworkOutput(TypedDict, closed=True):
    framework_name: NotRequired["capo_backup.types.framework_name.FrameworkName"]
    """<p>The unique name of the framework. The name must be between 1 and 256 characters, starting with a letter, and consisting of letters (a-z, A-Z), numbers (0-9), and underscores (_).</p>"""
    framework_arn: NotRequired["capo_backup.types.arn.ARN"]
    """<p>An Amazon Resource Name (ARN) that uniquely identifies a resource. The format of the ARN depends on the resource type.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateFrameworkOutput:
    out: CreateFrameworkOutput = {}  # type: ignore[typeddict-item]
    if data.get("FrameworkName") is not None:
        out["framework_name"] = data["FrameworkName"]
    if data.get("FrameworkArn") is not None:
        out["framework_arn"] = data["FrameworkArn"]
    return out
