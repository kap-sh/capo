"""Generated from Smithy shape ``com.amazonaws.cloudtrail#EnableFederationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.event_data_store_arn
    import capo_cloudtrail.types.federation_role_arn
    import capo_cloudtrail.types.federation_status


class EnableFederationResponse(TypedDict, closed=True):
    event_data_store_arn: NotRequired[
        "capo_cloudtrail.types.event_data_store_arn.EventDataStoreArn"
    ]
    """<p> The ARN of the event data store for which you enabled Lake query federation. </p>"""
    federation_status: NotRequired[
        "capo_cloudtrail.types.federation_status.FederationStatus"
    ]
    """<p> The federation status. </p>"""
    federation_role_arn: NotRequired[
        "capo_cloudtrail.types.federation_role_arn.FederationRoleArn"
    ]
    """<p> The ARN of the federation role. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EnableFederationResponse:
    out: EnableFederationResponse = {}  # type: ignore[typeddict-item]
    if data.get("EventDataStoreArn") is not None:
        out["event_data_store_arn"] = data["EventDataStoreArn"]
    if data.get("FederationStatus") is not None:
        import capo_cloudtrail.types.federation_status

        out["federation_status"] = (
            capo_cloudtrail.types.federation_status._deserialize_aws_json_1_1(
                data["FederationStatus"]
            )
        )
    if data.get("FederationRoleArn") is not None:
        out["federation_role_arn"] = data["FederationRoleArn"]
    return out
