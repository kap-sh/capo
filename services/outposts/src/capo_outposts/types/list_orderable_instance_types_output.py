"""Generated from Smithy shape ``com.amazonaws.outposts#ListOrderableInstanceTypesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.detailed_instance_type_list_definition
    import capo_outposts.types.token


class ListOrderableInstanceTypesOutput(TypedDict, closed=True):
    instance_types: NotRequired[
        "capo_outposts.types.detailed_instance_type_list_definition.DetailedInstanceTypeListDefinition"
    ]
    """<p>Information about the instance types that can be ordered for the Outpost.</p>"""
    next_token: NotRequired["capo_outposts.types.token.Token"]
    """<p>The pagination token.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListOrderableInstanceTypesOutput:
    out: ListOrderableInstanceTypesOutput = {}  # type: ignore[typeddict-item]
    if data.get("InstanceTypes") is not None:
        import capo_outposts.types.detailed_instance_type_list_definition

        out["instance_types"] = (
            capo_outposts.types.detailed_instance_type_list_definition._deserialize_json(
                data["InstanceTypes"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
