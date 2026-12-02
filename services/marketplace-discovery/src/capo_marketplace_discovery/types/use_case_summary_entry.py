"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#UseCaseSummaryEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_marketplace_discovery.errors import DeserializationError

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.use_case_information


class UseCaseSummaryEntry(TypedDict, closed=True):
    use_case: "capo_marketplace_discovery.types.use_case_information.UseCaseInformation"
    """<p>The name and identifier of the use case.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UseCaseSummaryEntry) -> dict:
    out: dict = {}
    import capo_marketplace_discovery.types.use_case_information

    out["useCase"] = (
        capo_marketplace_discovery.types.use_case_information.serialize_json(
            value["use_case"]
        )
    )
    return out


def deserialize_json(data: dict) -> UseCaseSummaryEntry:
    out: UseCaseSummaryEntry = {}  # type: ignore[typeddict-item]
    if data.get("useCase") is not None:
        import capo_marketplace_discovery.types.use_case_information

        out["use_case"] = (
            capo_marketplace_discovery.types.use_case_information.deserialize_json(
                data["useCase"]
            )
        )
    else:
        raise DeserializationError("UseCaseSummaryEntry.use_case required")
    return out
