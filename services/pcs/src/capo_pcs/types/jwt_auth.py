"""Generated from Smithy shape ``com.amazonaws.pcs#JwtAuth``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pcs.types.jwt_key


class JwtAuth(TypedDict, closed=True):
    jwt_key: NotRequired["capo_pcs.types.jwt_key.JwtKey"]
    """<p>The JWT key for Slurm REST API authentication.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> JwtAuth:
    out: JwtAuth = {}  # type: ignore[typeddict-item]
    if data.get("jwtKey") is not None:
        import capo_pcs.types.jwt_key

        out["jwt_key"] = capo_pcs.types.jwt_key._deserialize_aws_json_1_0(
            data["jwtKey"]
        )
    return out
