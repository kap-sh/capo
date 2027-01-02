"""Generated from Smithy shape ``com.amazonaws.devopsguru#CloudFormationCollection``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.stack_names


class CloudFormationCollection(TypedDict, closed=True):
    stack_names: NotRequired["capo_devops_guru.types.stack_names.StackNames"]
    """<p> An array of CloudFormation stack names. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CloudFormationCollection) -> dict:
    out: dict = {}
    if "stack_names" in value:
        import capo_devops_guru.types.stack_names

        out["StackNames"] = capo_devops_guru.types.stack_names._serialize_json(
            value["stack_names"]
        )
    return out


def _deserialize_json(data: dict) -> CloudFormationCollection:
    out: CloudFormationCollection = {}  # type: ignore[typeddict-item]
    if data.get("StackNames") is not None:
        import capo_devops_guru.types.stack_names

        out["stack_names"] = capo_devops_guru.types.stack_names._deserialize_json(
            data["StackNames"]
        )
    return out
