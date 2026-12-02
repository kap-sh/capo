"""Generated from Smithy shape ``com.amazonaws.assurance#AssessmentOutcomeStat``."""

from typing import Literal, TypeAlias, cast

"""<p>How AWS Assurance combines the scores of the assessments in one bucket:</p> <ul> <li> <p> <code>AVG</code> – The mean of the scores. An assessment that ran more often counts more.</p> </li> <li> <p> <code>LAST</code> – The score of the newest assessment.</p> </li> <li> <p> <code>MAX</code> – The highest score.</p> </li> <li> <p> <code>MIN</code> – The lowest score.</p> </li> </ul>"""
AssessmentOutcomeStat: TypeAlias = Literal[
    "LAST",
    "MAX",
    "MIN",
    "AVG",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AssessmentOutcomeStat) -> str:
    return value


def deserialize_cbor(data: str) -> AssessmentOutcomeStat:
    return cast(AssessmentOutcomeStat, data)
