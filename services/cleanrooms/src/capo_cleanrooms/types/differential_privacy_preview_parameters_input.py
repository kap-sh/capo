"""Generated from Smithy shape ``com.amazonaws.cleanrooms#DifferentialPrivacyPreviewParametersInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.epsilon
    import capo_cleanrooms.types.users_noise_per_query


class DifferentialPrivacyPreviewParametersInput(TypedDict, closed=True):
    epsilon: "capo_cleanrooms.types.epsilon.Epsilon"
    """<p>The epsilon value that you want to preview.</p>"""
    users_noise_per_query: (
        "capo_cleanrooms.types.users_noise_per_query.UsersNoisePerQuery"
    )
    """<p>Noise added per query is measured in terms of the number of users whose contributions you want to obscure. This value governs the rate at which the privacy budget is depleted.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DifferentialPrivacyPreviewParametersInput) -> dict:
    out: dict = {}
    out["epsilon"] = value["epsilon"]
    out["usersNoisePerQuery"] = value["users_noise_per_query"]
    return out
