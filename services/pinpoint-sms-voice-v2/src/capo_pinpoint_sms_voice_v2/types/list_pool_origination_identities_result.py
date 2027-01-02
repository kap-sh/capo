"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#ListPoolOriginationIdentitiesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.next_token
    import capo_pinpoint_sms_voice_v2.types.origination_identity_metadata_list


class ListPoolOriginationIdentitiesResult(TypedDict, closed=True):
    pool_arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) for the pool.</p>"""
    pool_id: NotRequired["str"]
    """<p>The unique PoolId of the pool.</p>"""
    origination_identities: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.origination_identity_metadata_list.OriginationIdentityMetadataList"
    ]
    """<p>An array of any OriginationIdentityMetadata objects.</p>"""
    next_token: NotRequired["capo_pinpoint_sms_voice_v2.types.next_token.NextToken"]
    """<p>The token to be used for the next set of paginated results. If this field is empty then there are no more results.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListPoolOriginationIdentitiesResult:
    out: ListPoolOriginationIdentitiesResult = {}  # type: ignore[typeddict-item]
    if data.get("PoolArn") is not None:
        out["pool_arn"] = data["PoolArn"]
    if data.get("PoolId") is not None:
        out["pool_id"] = data["PoolId"]
    if data.get("OriginationIdentities") is not None:
        import capo_pinpoint_sms_voice_v2.types.origination_identity_metadata_list

        out["origination_identities"] = (
            capo_pinpoint_sms_voice_v2.types.origination_identity_metadata_list._deserialize_aws_json_1_0(
                data["OriginationIdentities"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
