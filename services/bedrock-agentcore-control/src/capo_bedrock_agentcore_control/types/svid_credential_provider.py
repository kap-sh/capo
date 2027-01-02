"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#SvidCredentialProvider``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.jwt_svid_audience_list
    import capo_bedrock_agentcore_control.types.svid_signing_algorithm


class SvidCredentialProvider(TypedDict, closed=True):
    audiences: NotRequired[
        "capo_bedrock_agentcore_control.types.jwt_svid_audience_list.JWTSvidAudienceList"
    ]
    """<p>The intended recipient of the web identity token. This value populates the <code>aud</code> claim in the JWT and should identify the service or application that will validate and use the token. The external service should verify this claim to ensure the token was intended for their use. Currently, you can specify only one audience.</p>"""
    signing_algorithm: NotRequired[
        "capo_bedrock_agentcore_control.types.svid_signing_algorithm.SvidSigningAlgorithm"
    ]
    """<p>The cryptographic algorithm to use for signing the JSON Web Token (JWT). Valid values:</p> <ul> <li> <p> <code>RS256</code> - RSA with SHA-256</p> </li> <li> <p> <code>ES384</code> - ECDSA using the P-384 curve with SHA-384</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SvidCredentialProvider) -> dict:
    out: dict = {}
    if "audiences" in value:
        import capo_bedrock_agentcore_control.types.jwt_svid_audience_list

        out["audiences"] = (
            capo_bedrock_agentcore_control.types.jwt_svid_audience_list._serialize_json(
                value["audiences"]
            )
        )
    if "signing_algorithm" in value:
        import capo_bedrock_agentcore_control.types.svid_signing_algorithm

        out["signingAlgorithm"] = (
            capo_bedrock_agentcore_control.types.svid_signing_algorithm._serialize_json(
                value["signing_algorithm"]
            )
        )
    return out


def _deserialize_json(data: dict) -> SvidCredentialProvider:
    out: SvidCredentialProvider = {}  # type: ignore[typeddict-item]
    if data.get("audiences") is not None:
        import capo_bedrock_agentcore_control.types.jwt_svid_audience_list

        out["audiences"] = (
            capo_bedrock_agentcore_control.types.jwt_svid_audience_list._deserialize_json(
                data["audiences"]
            )
        )
    if data.get("signingAlgorithm") is not None:
        import capo_bedrock_agentcore_control.types.svid_signing_algorithm

        out["signing_algorithm"] = (
            capo_bedrock_agentcore_control.types.svid_signing_algorithm._deserialize_json(
                data["signingAlgorithm"]
            )
        )
    return out
