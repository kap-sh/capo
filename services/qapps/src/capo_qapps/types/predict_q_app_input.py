"""Generated from Smithy shape ``com.amazonaws.qapps#PredictQAppInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qapps.types.instance_id
    import capo_qapps.types.predict_q_app_input_options


class PredictQAppInput(TypedDict, closed=True):
    instance_id: "capo_qapps.types.instance_id.InstanceId"
    """<p>The unique identifier of the Amazon Q Business application environment instance.</p>"""
    options: NotRequired[
        "capo_qapps.types.predict_q_app_input_options.PredictQAppInputOptions"
    ]
    """<p>The input to generate the Q App definition from, either a conversation or problem statement.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PredictQAppInput) -> dict:
    out: dict = {}
    if "options" in value:
        import capo_qapps.types.predict_q_app_input_options

        out["options"] = capo_qapps.types.predict_q_app_input_options._serialize_json(
            value["options"]
        )
    return out
