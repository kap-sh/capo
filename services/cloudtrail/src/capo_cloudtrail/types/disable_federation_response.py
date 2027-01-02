"""Generated from Smithy shape ``com.amazonaws.cloudtrail#DisableFederationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.event_data_store_arn
    import capo_cloudtrail.types.federation_status


class DisableFederationResponse(TypedDict, closed=True):
    event_data_store_arn: NotRequired[
        "capo_cloudtrail.types.event_data_store_arn.EventDataStoreArn"
    ]
    """<p> The ARN of the event data store for which you disabled Lake query federation. </p>"""
    federation_status: NotRequired[
        "capo_cloudtrail.types.federation_status.FederationStatus"
    ]
    """<p> The federation status. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DisableFederationResponse:
    out: DisableFederationResponse = {}  # type: ignore[typeddict-item]
    if data.get("EventDataStoreArn") is not None:
        out["event_data_store_arn"] = data["EventDataStoreArn"]
    if data.get("FederationStatus") is not None:
        import capo_cloudtrail.types.federation_status

        out["federation_status"] = (
            capo_cloudtrail.types.federation_status._deserialize_aws_json_1_1(
                data["FederationStatus"]
            )
        )
    return out
