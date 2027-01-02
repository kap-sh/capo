"""Generated from Smithy shape ``com.amazonaws.servicecatalog#DescribeServiceActionOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog.types.service_action_detail


class DescribeServiceActionOutput(TypedDict, closed=True):
    service_action_detail: NotRequired[
        "capo_service_catalog.types.service_action_detail.ServiceActionDetail"
    ]
    """<p>Detailed information about the self-service action.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeServiceActionOutput:
    out: DescribeServiceActionOutput = {}  # type: ignore[typeddict-item]
    if data.get("ServiceActionDetail") is not None:
        import capo_service_catalog.types.service_action_detail

        out["service_action_detail"] = (
            capo_service_catalog.types.service_action_detail._deserialize_aws_json_1_1(
                data["ServiceActionDetail"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeServiceActionOutput:
    out: DescribeServiceActionOutput = {}  # type: ignore[typeddict-item]
    if data.get("ServiceActionDetail") is not None:
        import capo_service_catalog.types.service_action_detail

        out["service_action_detail"] = (
            capo_service_catalog.types.service_action_detail._deserialize_cbor(
                data["ServiceActionDetail"]
            )
        )
    return out
