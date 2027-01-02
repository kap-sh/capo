"""Generated from Smithy shape ``com.amazonaws.ecr#GetAuthorizationTokenResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.authorization_data_list


class GetAuthorizationTokenResponse(TypedDict, closed=True):
    authorization_data: NotRequired[
        "capo_ecr.types.authorization_data_list.AuthorizationDataList"
    ]
    """<p>A list of authorization token data objects that correspond to the <code>registryIds</code> values in the request.</p> <note> <p>The size of the authorization token returned by Amazon ECR is not fixed. We recommend that you don't make assumptions about the maximum size.</p> </note>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetAuthorizationTokenResponse:
    out: GetAuthorizationTokenResponse = {}  # type: ignore[typeddict-item]
    if data.get("authorizationData") is not None:
        import capo_ecr.types.authorization_data_list

        out["authorization_data"] = (
            capo_ecr.types.authorization_data_list._deserialize_aws_json_1_1(
                data["authorizationData"]
            )
        )
    return out
