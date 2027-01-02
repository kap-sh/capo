"""Generated from Smithy shape ``com.amazonaws.dax#CreateSubnetGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dax.types.subnet_group


class CreateSubnetGroupResponse(TypedDict, closed=True):
    subnet_group: NotRequired["capo_dax.types.subnet_group.SubnetGroup"]
    """<p>Represents the output of a <i>CreateSubnetGroup</i> operation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateSubnetGroupResponse:
    out: CreateSubnetGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("SubnetGroup") is not None:
        import capo_dax.types.subnet_group

        out["subnet_group"] = capo_dax.types.subnet_group._deserialize_aws_json_1_1(
            data["SubnetGroup"]
        )
    return out
