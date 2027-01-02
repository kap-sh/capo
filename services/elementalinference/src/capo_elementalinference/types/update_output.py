"""Generated from Smithy shape ``com.amazonaws.elementalinference#UpdateOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elementalinference.types.output_config
    import capo_elementalinference.types.output_status
    import capo_elementalinference.types.resource_description
    import capo_elementalinference.types.resource_name


class UpdateOutput(TypedDict, closed=True):
    name: "capo_elementalinference.types.resource_name.ResourceName"
    """<p>The name of the output.</p>"""
    output_config: "capo_elementalinference.types.output_config.OutputConfig"
    """<p>A typed property for an output in a feed. It identifies the action for Elemental Inference to perform. It also provides a repository for the results of that action. For example, CroppingConfig output will contain the metadata for the crop feature. </p>"""
    status: "capo_elementalinference.types.output_status.OutputStatus"
    """<p>The status of the output.</p>"""
    description: NotRequired[
        "capo_elementalinference.types.resource_description.ResourceDescription"
    ]
    """<p>A description of the output.</p>"""
    from_association: NotRequired["bool"]
    """<p>Elemental Inference originally sets this parameter to True if this output was created by AssociateFeed or to False if this output was created by CreateFeed or UpdateFeed. </p> <p>You must not change this value. Therefore, use GetFeed to determine the current value. Then in the UpdateFeed request, if the current value is True, include this parameter with a value of True. If it's False, omit the parameter. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateOutput) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    import capo_elementalinference.types.output_config

    out["outputConfig"] = capo_elementalinference.types.output_config._serialize_json(
        value["output_config"]
    )
    import capo_elementalinference.types.output_status

    out["status"] = capo_elementalinference.types.output_status._serialize_json(
        value["status"]
    )
    if "description" in value:
        out["description"] = value["description"]
    if "from_association" in value:
        out["fromAssociation"] = value["from_association"]
    return out
