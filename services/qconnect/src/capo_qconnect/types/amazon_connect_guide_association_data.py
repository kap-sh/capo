"""Generated from Smithy shape ``com.amazonaws.qconnect#AmazonConnectGuideAssociationData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.generic_arn


class AmazonConnectGuideAssociationData(TypedDict, closed=True):
    flow_id: NotRequired["capo_qconnect.types.generic_arn.GenericArn"]
    """<p> The Amazon Resource Name (ARN) of an Connect Customer flow. Step-by-step guides are a type of flow.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AmazonConnectGuideAssociationData) -> dict:
    out: dict = {}
    if "flow_id" in value:
        out["flowId"] = value["flow_id"]
    return out


def _deserialize_json(data: dict) -> AmazonConnectGuideAssociationData:
    out: AmazonConnectGuideAssociationData = {}  # type: ignore[typeddict-item]
    if data.get("flowId") is not None:
        out["flow_id"] = data["flowId"]
    return out
