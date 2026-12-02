"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#AwsBillingPaymentOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.dpop_jwk


class AwsBillingPaymentOptions(TypedDict, closed=True):
    dpop_jwk: NotRequired["capo_bedrock_agentcore.types.dpop_jwk.DpopJwk"]
    """<p>The agent's public key for Demonstrating Proof of Possession (DPoP), as described in RFC 9449. If you specify a key, the payment token is bound to it, and the seller can verify that the token is presented by the holder of the matching private key. If you don't specify a key, the payment token isn't bound to a key.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AwsBillingPaymentOptions) -> dict:
    out: dict = {}
    if "dpop_jwk" in value:
        import capo_bedrock_agentcore.types.dpop_jwk

        out["dpopJwk"] = capo_bedrock_agentcore.types.dpop_jwk.serialize_json(
            value["dpop_jwk"]
        )
    return out


def deserialize_json(data: dict) -> AwsBillingPaymentOptions:
    out: AwsBillingPaymentOptions = {}  # type: ignore[typeddict-item]
    if data.get("dpopJwk") is not None:
        import capo_bedrock_agentcore.types.dpop_jwk

        out["dpop_jwk"] = capo_bedrock_agentcore.types.dpop_jwk.deserialize_json(
            data["dpopJwk"]
        )
    return out
