"""Generated from Smithy shape ``com.amazonaws.ecrpublic#GetAuthorizationTokenResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.authorization_data


class GetAuthorizationTokenResponse(TypedDict, closed=True):
    authorization_data: NotRequired[
        "capo_ecr_public.types.authorization_data.AuthorizationData"
    ]
    """<p>An authorization token data object that corresponds to a public registry.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetAuthorizationTokenResponse:
    out: GetAuthorizationTokenResponse = {}  # type: ignore[typeddict-item]
    if data.get("authorizationData") is not None:
        import capo_ecr_public.types.authorization_data

        out["authorization_data"] = (
            capo_ecr_public.types.authorization_data._deserialize_aws_json_1_1(
                data["authorizationData"]
            )
        )
    return out
