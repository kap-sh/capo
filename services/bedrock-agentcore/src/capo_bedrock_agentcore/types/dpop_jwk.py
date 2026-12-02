"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#DpopJwk``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.jwk_elliptic_curve
    import capo_bedrock_agentcore.types.jwk_key_type


class DpopJwk(TypedDict, closed=True):
    kty: "capo_bedrock_agentcore.types.jwk_key_type.JwkKeyType"
    """<p>The key type. The only valid value is <code>EC</code>.</p>"""
    crv: "capo_bedrock_agentcore.types.jwk_elliptic_curve.JwkEllipticCurve"
    """<p>The elliptic curve of the key.</p>"""
    x: "str"
    """<p>The x-coordinate of the elliptic curve point, base64url-encoded.</p>"""
    y: "str"
    """<p>The y-coordinate of the elliptic curve point, base64url-encoded.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DpopJwk) -> dict:
    out: dict = {}
    import capo_bedrock_agentcore.types.jwk_key_type

    out["kty"] = capo_bedrock_agentcore.types.jwk_key_type.serialize_json(value["kty"])
    import capo_bedrock_agentcore.types.jwk_elliptic_curve

    out["crv"] = capo_bedrock_agentcore.types.jwk_elliptic_curve.serialize_json(
        value["crv"]
    )
    out["x"] = value["x"]
    out["y"] = value["y"]
    return out


def deserialize_json(data: dict) -> DpopJwk:
    out: DpopJwk = {}  # type: ignore[typeddict-item]
    if data.get("kty") is not None:
        import capo_bedrock_agentcore.types.jwk_key_type

        out["kty"] = capo_bedrock_agentcore.types.jwk_key_type.deserialize_json(
            data["kty"]
        )
    else:
        import typing

        out["kty"] = typing.cast(
            "capo_bedrock_agentcore.types.jwk_key_type.JwkKeyType", ""
        )
    if data.get("crv") is not None:
        import capo_bedrock_agentcore.types.jwk_elliptic_curve

        out["crv"] = capo_bedrock_agentcore.types.jwk_elliptic_curve.deserialize_json(
            data["crv"]
        )
    else:
        import typing

        out["crv"] = typing.cast(
            "capo_bedrock_agentcore.types.jwk_elliptic_curve.JwkEllipticCurve", ""
        )
    if data.get("x") is not None:
        out["x"] = data["x"]
    else:
        out["x"] = ""
    if data.get("y") is not None:
        out["y"] = data["y"]
    else:
        out["y"] = ""
    return out
