"""Generated from Smithy shape ``com.amazonaws.qbusiness#HallucinationReductionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.hallucination_reduction_control


class HallucinationReductionConfiguration(TypedDict, closed=True):
    hallucination_reduction_control: NotRequired[
        "capo_qbusiness.types.hallucination_reduction_control.HallucinationReductionControl"
    ]
    """<p>Controls whether hallucination reduction has been enabled or disabled for your application. The default status is <code>DISABLED</code>. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: HallucinationReductionConfiguration) -> dict:
    out: dict = {}
    if "hallucination_reduction_control" in value:
        import capo_qbusiness.types.hallucination_reduction_control

        out["hallucinationReductionControl"] = (
            capo_qbusiness.types.hallucination_reduction_control._serialize_json(
                value["hallucination_reduction_control"]
            )
        )
    return out


def _deserialize_json(data: dict) -> HallucinationReductionConfiguration:
    out: HallucinationReductionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("hallucinationReductionControl") is not None:
        import capo_qbusiness.types.hallucination_reduction_control

        out["hallucination_reduction_control"] = (
            capo_qbusiness.types.hallucination_reduction_control._deserialize_json(
                data["hallucinationReductionControl"]
            )
        )
    return out
