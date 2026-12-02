"""Generated from Smithy shape ``com.amazonaws.quicksight#IdpClientSecretInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.regional_secret_manager_arn_map


class IdpClientSecretInput(TypedDict, closed=True):
    regional_secret_manager_arns: "capo_quicksight.types.regional_secret_manager_arn_map.RegionalSecretManagerArnMap"
    """<p>The ARN of the Amazon Web Services Secrets Manager secret that holds the client secret, for each Region.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: IdpClientSecretInput) -> dict:
    out: dict = {}
    import capo_quicksight.types.regional_secret_manager_arn_map

    out["RegionalSecretManagerArns"] = (
        capo_quicksight.types.regional_secret_manager_arn_map.serialize_json(
            value["regional_secret_manager_arns"]
        )
    )
    return out


def deserialize_json(data: dict) -> IdpClientSecretInput:
    out: IdpClientSecretInput = {}  # type: ignore[typeddict-item]
    if data.get("RegionalSecretManagerArns") is not None:
        import capo_quicksight.types.regional_secret_manager_arn_map

        out["regional_secret_manager_arns"] = (
            capo_quicksight.types.regional_secret_manager_arn_map.deserialize_json(
                data["RegionalSecretManagerArns"]
            )
        )
    else:
        out["regional_secret_manager_arns"] = {}
    return out
