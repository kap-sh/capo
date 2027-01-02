"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelAccessConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.accept_eula


class ModelAccessConfig(TypedDict, closed=True):
    accept_eula: NotRequired["capo_sagemaker.types.accept_eula.AcceptEula"]
    """<p>Specifies agreement to the model end-user license agreement (EULA). The <code>AcceptEula</code> value must be explicitly defined as <code>True</code> in order to accept the EULA that this model requires. You are responsible for reviewing and complying with any applicable license terms and making sure they are acceptable for your use case before downloading or using a model.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModelAccessConfig) -> dict:
    out: dict = {}
    if "accept_eula" in value:
        out["AcceptEula"] = value["accept_eula"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> ModelAccessConfig:
    out: ModelAccessConfig = {}  # type: ignore[typeddict-item]
    if data.get("AcceptEula") is not None:
        out["accept_eula"] = data["AcceptEula"]
    return out
