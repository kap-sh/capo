"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#QConnectIntegrationIdentifier``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.arn


class QConnectIntegrationIdentifier(TypedDict, closed=True):
    knowledge_base_arn: "capo_connectcampaignsv2.types.arn.Arn"


# --- restJson1 ser/de ---
def _serialize_json(value: QConnectIntegrationIdentifier) -> dict:
    out: dict = {}
    out["knowledgeBaseArn"] = value["knowledge_base_arn"]
    return out
