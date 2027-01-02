"""Generated from Smithy shape ``com.amazonaws.sagemaker#Autotune``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.autotune_mode


class Autotune(TypedDict, closed=True):
    mode: NotRequired["capo_sagemaker.types.autotune_mode.AutotuneMode"]
    """<p>Set <code>Mode</code> to <code>Enabled</code> if you want to use Autotune.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Autotune) -> dict:
    out: dict = {}
    if "mode" in value:
        import capo_sagemaker.types.autotune_mode

        out["Mode"] = capo_sagemaker.types.autotune_mode._serialize_aws_json_1_1(
            value["mode"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> Autotune:
    out: Autotune = {}  # type: ignore[typeddict-item]
    if data.get("Mode") is not None:
        import capo_sagemaker.types.autotune_mode

        out["mode"] = capo_sagemaker.types.autotune_mode._deserialize_aws_json_1_1(
            data["Mode"]
        )
    return out
