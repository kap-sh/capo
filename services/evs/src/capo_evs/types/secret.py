"""Generated from Smithy shape ``com.amazonaws.evs#Secret``."""

from typing_extensions import NotRequired, TypedDict


class Secret(TypedDict, closed=True):
    secret_arn: NotRequired["str"]
    """<p> The Amazon Resource Name (ARN) of the secret.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> Secret:
    out: Secret = {}  # type: ignore[typeddict-item]
    if data.get("secretArn") is not None:
        out["secret_arn"] = data["secretArn"]
    return out
