"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#CaseStudyResourceType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of a case study resource. This field has one of the following values:</p> <dl> <dt>CASE_STUDY_WEBSITE</dt> <dd> <p>A link to a public web page about the case study.</p> </dd> </dl>"""
CaseStudyResourceType: TypeAlias = Literal["CASE_STUDY_WEBSITE",]


# --- restJson1 ser/de ---
def serialize_json(value: CaseStudyResourceType) -> str:
    return value


def deserialize_json(data: str) -> CaseStudyResourceType:
    return cast(CaseStudyResourceType, data)
