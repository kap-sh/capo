"""Generated from Smithy shape ``com.amazonaws.sagemaker#AdditionalEnis``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.efa_enis


class AdditionalEnis(TypedDict, closed=True):
    efa_enis: NotRequired["capo_sagemaker.types.efa_enis.EfaEnis"]
    """<p>A list of Elastic Fabric Adapter (EFA) ENIs associated with the instance.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AdditionalEnis:
    out: AdditionalEnis = {}  # type: ignore[typeddict-item]
    if data.get("EfaEnis") is not None:
        import capo_sagemaker.types.efa_enis

        out["efa_enis"] = capo_sagemaker.types.efa_enis._deserialize_aws_json_1_1(
            data["EfaEnis"]
        )
    return out
