"""Generated from Smithy shape ``com.amazonaws.directconnect#UpdateResiliencyGroupResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_direct_connect.types.resiliency_group


class UpdateResiliencyGroupResult(TypedDict, closed=True):
    resiliency_group: NotRequired[
        "capo_direct_connect.types.resiliency_group.ResiliencyGroup"
    ]
    """<p>Information about the resiliency group.</p>"""


# --- awsJson1_1 ser/de ---
def deserialize_aws_json_1_1(data: dict) -> UpdateResiliencyGroupResult:
    out: UpdateResiliencyGroupResult = {}  # type: ignore[typeddict-item]
    if data.get("resiliencyGroup") is not None:
        import capo_direct_connect.types.resiliency_group

        out["resiliency_group"] = (
            capo_direct_connect.types.resiliency_group.deserialize_aws_json_1_1(
                data["resiliencyGroup"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def deserialize_cbor(data: dict) -> UpdateResiliencyGroupResult:
    out: UpdateResiliencyGroupResult = {}  # type: ignore[typeddict-item]
    if data.get("resiliencyGroup") is not None:
        import capo_direct_connect.types.resiliency_group

        out["resiliency_group"] = (
            capo_direct_connect.types.resiliency_group.deserialize_cbor(
                data["resiliencyGroup"]
            )
        )
    return out
