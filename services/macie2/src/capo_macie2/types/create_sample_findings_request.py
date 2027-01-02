"""Generated from Smithy shape ``com.amazonaws.macie2#CreateSampleFindingsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__list_of_finding_type


class CreateSampleFindingsRequest(TypedDict, closed=True):
    finding_types: NotRequired[
        "capo_macie2.types.__list_of_finding_type.__listOfFindingType"
    ]
    """<p>An array of finding types, one for each type of sample finding to create. To create a sample of every type of finding that Amazon Macie supports, don't include this array in your request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateSampleFindingsRequest) -> dict:
    out: dict = {}
    if "finding_types" in value:
        import capo_macie2.types.__list_of_finding_type

        out["findingTypes"] = capo_macie2.types.__list_of_finding_type._serialize_json(
            value["finding_types"]
        )
    return out
