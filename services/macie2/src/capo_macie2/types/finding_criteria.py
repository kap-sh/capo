"""Generated from Smithy shape ``com.amazonaws.macie2#FindingCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.criterion


class FindingCriteria(TypedDict, closed=True):
    criterion: NotRequired["capo_macie2.types.criterion.Criterion"]
    """<p>A condition that specifies the property, operator, and one or more values to use to filter the results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FindingCriteria) -> dict:
    out: dict = {}
    if "criterion" in value:
        import capo_macie2.types.criterion

        out["criterion"] = capo_macie2.types.criterion._serialize_json(
            value["criterion"]
        )
    return out


def _deserialize_json(data: dict) -> FindingCriteria:
    out: FindingCriteria = {}  # type: ignore[typeddict-item]
    if data.get("criterion") is not None:
        import capo_macie2.types.criterion

        out["criterion"] = capo_macie2.types.criterion._deserialize_json(
            data["criterion"]
        )
    return out
