"""Generated from Smithy shape ``com.amazonaws.quicksight#IdcTrustedTokenIssuerConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.idc_trusted_token_issuer_arn


class IdcTrustedTokenIssuerConfig(TypedDict, closed=True):
    idc_trusted_token_issuer_arn: (
        "capo_quicksight.types.idc_trusted_token_issuer_arn.IdcTrustedTokenIssuerArn"
    )
    """<p>The ARN of the trusted token issuer in IAM Identity Center.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IdcTrustedTokenIssuerConfig) -> dict:
    out: dict = {}
    out["IdcTrustedTokenIssuerArn"] = value["idc_trusted_token_issuer_arn"]
    return out


def _deserialize_json(data: dict) -> IdcTrustedTokenIssuerConfig:
    out: IdcTrustedTokenIssuerConfig = {}  # type: ignore[typeddict-item]
    if data.get("IdcTrustedTokenIssuerArn") is not None:
        out["idc_trusted_token_issuer_arn"] = data["IdcTrustedTokenIssuerArn"]
    else:
        out["idc_trusted_token_issuer_arn"] = ""
    return out
