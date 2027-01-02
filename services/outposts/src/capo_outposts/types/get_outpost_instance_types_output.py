"""Generated from Smithy shape ``com.amazonaws.outposts#GetOutpostInstanceTypesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.instance_type_list_definition
    import capo_outposts.types.outpost_arn
    import capo_outposts.types.outpost_id
    import capo_outposts.types.token


class GetOutpostInstanceTypesOutput(TypedDict, closed=True):
    instance_types: NotRequired[
        "capo_outposts.types.instance_type_list_definition.InstanceTypeListDefinition"
    ]
    next_token: NotRequired["capo_outposts.types.token.Token"]
    outpost_id: NotRequired["capo_outposts.types.outpost_id.OutpostId"]
    """<p> The ID of the Outpost. </p>"""
    outpost_arn: NotRequired["capo_outposts.types.outpost_arn.OutpostArn"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetOutpostInstanceTypesOutput:
    out: GetOutpostInstanceTypesOutput = {}  # type: ignore[typeddict-item]
    if data.get("InstanceTypes") is not None:
        import capo_outposts.types.instance_type_list_definition

        out["instance_types"] = (
            capo_outposts.types.instance_type_list_definition._deserialize_json(
                data["InstanceTypes"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("OutpostId") is not None:
        out["outpost_id"] = data["OutpostId"]
    if data.get("OutpostArn") is not None:
        out["outpost_arn"] = data["OutpostArn"]
    return out
