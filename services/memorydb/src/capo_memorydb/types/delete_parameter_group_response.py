"""Generated from Smithy shape ``com.amazonaws.memorydb#DeleteParameterGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_memorydb.types.parameter_group


class DeleteParameterGroupResponse(TypedDict, closed=True):
    parameter_group: NotRequired["capo_memorydb.types.parameter_group.ParameterGroup"]
    """<p>The parameter group that has been deleted.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteParameterGroupResponse:
    out: DeleteParameterGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("ParameterGroup") is not None:
        import capo_memorydb.types.parameter_group

        out["parameter_group"] = (
            capo_memorydb.types.parameter_group._deserialize_aws_json_1_1(
                data["ParameterGroup"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DeleteParameterGroupResponse:
    out: DeleteParameterGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("ParameterGroup") is not None:
        import capo_memorydb.types.parameter_group

        out["parameter_group"] = capo_memorydb.types.parameter_group._deserialize_cbor(
            data["ParameterGroup"]
        )
    return out
