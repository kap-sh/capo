"""Generated from Smithy shape ``com.amazonaws.devopsguru#UpdateCloudFormationCollectionFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.update_stack_names


class UpdateCloudFormationCollectionFilter(TypedDict, closed=True):
    stack_names: NotRequired[
        "capo_devops_guru.types.update_stack_names.UpdateStackNames"
    ]
    """<p> An array of the names of the Amazon Web Services CloudFormation stacks to update. You can specify up to 500 Amazon Web Services CloudFormation stacks. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateCloudFormationCollectionFilter) -> dict:
    out: dict = {}
    if "stack_names" in value:
        import capo_devops_guru.types.update_stack_names

        out["StackNames"] = capo_devops_guru.types.update_stack_names._serialize_json(
            value["stack_names"]
        )
    return out
