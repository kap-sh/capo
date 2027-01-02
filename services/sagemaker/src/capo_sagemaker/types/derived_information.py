"""Generated from Smithy shape ``com.amazonaws.sagemaker#DerivedInformation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.data_input_config


class DerivedInformation(TypedDict, closed=True):
    derived_data_input_config: NotRequired[
        "capo_sagemaker.types.data_input_config.DataInputConfig"
    ]
    """<p>The data input configuration that SageMaker Neo automatically derived for the model. When SageMaker Neo derives this information, you don't need to specify the data input configuration when you create a compilation job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DerivedInformation:
    out: DerivedInformation = {}  # type: ignore[typeddict-item]
    if data.get("DerivedDataInputConfig") is not None:
        out["derived_data_input_config"] = data["DerivedDataInputConfig"]
    return out
